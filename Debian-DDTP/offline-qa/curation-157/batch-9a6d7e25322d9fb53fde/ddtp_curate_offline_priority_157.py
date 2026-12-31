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
EXPECTED_SOURCE = {'open-iscsi': '5f76e462c6c89fa0015480bdece68f9eaa4b1ea69c7e92d1c53f4ad1e9517fef', 'vsftpd': '183bad66ed3279497fe800fa63cc278624a5a1ab5d6bf4859e938d579f5e7ebb', 'sendmail-base': '575dd7c349f98b0d0c6010dfe21ab9f0da79b81a8fd84797bab04a964febd710', 'dovecot-imapd': 'c858799f3616bc6f6337b00a505092b88c706e6daa2afb20a6d5c6bb4df5af19', 'imagemagick': 'd990456a083a5b9b516e83c0dd198c00b60e2fa8d2180b1db1c604959554390a'}  # gitleaks:allow - public source SHA256
TEXT = {'open-iscsi': ['Verktyg för iSCSI-initierare', ['Open-iSCSI-projektet är en snabb, transportoberoende implementation av RFC3720 iSCSI för flera plattformar.', 'Open-iSCSI är uppdelat i delar för användarrymden och kärnan.', 'Kärndelen av Open-iSCSI är kod skriven från grunden och licensierad under GPL. Kärndelen implementerar iSCSI-datavägen, det vill säga iSCSI Read och iSCSI Write, och består av tre laddningsbara moduler, scsi_transport_iscsi.ko, libiscsi.ko och iscsi_tcp.ko.', 'Användarrymden innehåller hela styrplanet, däribland konfigurationshantering, iSCSI Discovery, hantering av inloggning och utloggning, felhantering på anslutningsnivå och hantering av Nop-In och Nop-Out samt i framtiden textbehandling, iSNS, SLP, Radius med mera.', 'Open-iSCSI i användarrymden består av en demonprocess som heter iscsid och ett hanteringsverktyg, iscsiadm.', 'Detta paket innehåller demonen iscsid och hanteringsverktyget iscsiadm.']], 'vsftpd': ['Lättviktig och effektiv FTP-server med säkerhet i fokus', ['Detta paket tillhandahåller ”Very Secure FTP Daemon”, som skrivits från grunden med säkerheten i åtanke.', 'Det stöder både anonym och icke-anonym FTP-åtkomst, PAM-autentisering, bandbreddsbegränsning och Linux-funktionen sendfile().']], 'sendmail-base': ['Basfiler för den kraftfulla, effektiva och skalbara e-posttransportagenten', ['Sendmail är en alternativ e-posttransportagent (MTA) för Debian. Den lämpar sig för att hantera avancerade e-postkonfigurationer, vilket också innebär att konfigurationen kan vara komplicerad.', 'Detta paket innehåller basdelarna av sendmail-paketen som är oberoende av arkitektur.']], 'dovecot-imapd': ['Säker POP3/IMAP-server – IMAP-demon', ['Dovecot är en e-postserver vars främsta mål är säkerhet och mycket hög tillförlitlighet. Den anstränger sig för att hantera alla feltillstånd och kontrollera att alla data är giltiga, vilket gör den nästan omöjlig att få att krascha. Den stöder mbox/Maildir och sina egna dbox/mdbox-format och bör också vara ganska snabb, utbyggbar och portabel.', 'Detta paket innehåller Dovecots IMAP-server.']], 'imagemagick': ['Program för bildhantering – binärfiler', ['ImageMagick är en samling program för att skapa, redigera och sammanfoga punktuppbyggda bilder. Det kan läsa, konvertera och skriva bilder i en mängd format (över 100), däribland DPX, EXR, GIF, JPEG, JPEG-2000, PDF, PhotoCD, PNG, PostScript, SVG och TIFF. Med ImageMagick kan du förskjuta, vända, spegla, rotera, skala, skeva och transformera bilder, justera bildfärger, tillämpa olika specialeffekter eller rita text, linjer, polygoner, ellipser och Bézierkurvor. Alla dessa ändringar kan göras med skalkommandon eller via ett grafiskt X11-gränssnitt (display).', 'Detta är ett beroendepaket.', 'Detta paket innehåller länkar till binärfiler och manualsidor för specifika kanaldjup.']]}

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
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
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
