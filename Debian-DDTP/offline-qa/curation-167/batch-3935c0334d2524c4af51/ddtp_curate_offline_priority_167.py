#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'open-iscsi': '5f76e462c6c89fa0015480bdece68f9eaa4b1ea69c7e92d1c53f4ad1e9517fef', 'kde-style-breeze-data': 'e5454db41ed5a025188769c0c007659553c742c63c6f0baf51e5e2dad10d2841', 'light-locker': '2f3c98954a204533731de36decda46534300d1f921343f2988f6eacaf5b79713', 'remmina-plugin-secret': '1b1fc7cdebe23b4455cd4b0add6fa8fb195d790c4be143a893d90eef2abd1407', 'squid': 'bbc1c60f225ca01a10aa7066141e5972ab6beeb6de6d88fc0e05ff66d6ef4a78'}  # gitleaks:allow - public source SHA256
TEXT = {'open-iscsi': ['verktyg för iSCSI-initiatorer', ['Open-iSCSI-projektet är en plattformsoberoende implementation av iSCSI enligt RFC 3720 med hög prestanda och utan beroende av transportmetod.', 'Open-iSCSI är uppdelat i en användardel och en kärndel.', 'Kärndelen av Open-iSCSI är kod skriven från grunden och licensierad under GPL. Kärndelen implementerar iSCSI-datavägen, det vill säga läsning och skrivning via iSCSI, och består av tre laddningsbara moduler, scsi_transport_iscsi.ko, libiscsi.ko och iscsi_tcp.ko.', 'Användarrymden innehåller hela kontrollplanet, med konfigurationshanterare, iSCSI-upptäckt, inloggning och utloggning, felhantering på anslutningsnivå samt hantering av Nop-In och Nop-Out och i framtiden även texthantering, iSNS, SLP, Radius med mera.', 'Open-iSCSI i användarrymden består av en bakgrundsprocess som heter iscsid och ett hanteringsverktyg, iscsiadm.', 'Detta paket innehåller bakgrundsprocessen iscsid och hanteringsverktyget iscsiadm.']], 'kde-style-breeze-data': ['komponentstil för Qt och KDE-program – datafiler', ['Detta är standardstilen för gränssnittskomponenter i KDE:s Plasma-skrivbord.', 'Detta paket innehåller de arkitekturoberoende datafiler som används av temamodulen Breeze.', 'Detta paket ingår i temamodulen Breeze.']], 'light-locker': ['enkel skärmlåsare för bildskärmshanteraren lightDM', ['light-locker är en enkel skärmlåsare som strävar efter att ha enkla, rimliga och säkra standardinställningar och vara väl integrerad i skrivbordet utan skrivbordsspecifika beroenden.', 'Den förlitar sig på lightdm för att låsa och låsa upp sessionen via logind/systemd.']], 'remmina-plugin-secret': ['insticksmodul för hemligheter för Remmina', ['Remmina är en klient för fjärrskrivbord skriven i GTK+, avsedd att vara användbar för systemadministratörer och resenärer som behöver arbeta med många fjärrdatorer på såväl stora bildskärmar som små netbooks.', 'Remmina stöder flera nätverksprotokoll i ett integrerat och enhetligt användargränssnitt.', 'För närvarande stöds RDP, VNC, SPICE, WWW, X2Go, EXEC och SSH.', 'Detta paket innehåller Remminas insticksmodul för hemligheter, som gör det möjligt att lagra och hämta lösenord från GNOME Keyring eller KWallet.']], 'squid': ['fullfjädrad webbproxycache (HTTP-proxy med GnuTLS)', ['Squid är en cachande proxyserver med hög prestanda för webbklienter och stöder FTP-, ICY- och HTTP-dataobjekt.', 'Detta paket tillhandahåller binärfiler för Squid med stöd för HTTPS-funktioner utan SSL-Bump (HTTPS-avlyssning).']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
