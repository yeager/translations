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
EXPECTED_SOURCE = {'python3-coverage': '29f829612f72f14aebd0e2e91e23858ccf6f99c669e3a260eea2c2b0d335bae1', 'libfcitx5gclient2': '2e2341200a527cef1cf9e8eadf17e44b4d95c176fd011cc3d00c8b3ff7b2dba0', 'libzxing4': 'f3866acc1fad14e60cdef422a4c2b2526b1c59bddb0a2fa8d6d47f9311db9725'}  # gitleaks:allow - public source SHA256
TEXT = {'python3-coverage': ('verktyg för kodtäckning i Python – Python 3', ['Coverage.py är ett verktyg för att mäta kodtäckning i Python-program. Det övervakar programmet och noterar vilka delar av koden som har körts, och analyserar sedan källkoden för att identifiera kod som kunde ha körts men inte gjorde det.', 'Mätning av kodtäckning används vanligen för att bedöma testernas effektivitet. Den kan visa vilka delar av koden som testas och vilka som inte testas.', 'Detta paket installerar biblioteket coverage för Python 3 och programmet python3-coverage för att utföra och rapportera täckningstester.']), 'libfcitx5gclient2': ('GLib-baserat D-Bus-klientbibliotek för fcitx5', ['Fcitx5 är nästa generation av inmatningsramverket fcitx. Det ger en behaglig och modern inmatningsupplevelse med intuitiva grafiska konfigurationsverktyg. Ramverket är mycket utbyggbart och stöder verktygslådorna GTK+ och Qt, D-Bus-gränssnitt, en mängd skrivbordsmiljöer och ett utvecklarvänligt API.', 'Några av de nya funktionerna är stöd för både Wayland och Xorg samt möjligheten att efterlikna IBus Input Method Framework för att ge bättre kompatibilitet mellan olika Linuxdistributioner och skrivbordsmiljöer.', 'Detta paket tillhandahåller det GLib-baserade D-Bus-klientbiblioteket för fcitx5.']), 'libzxing4': ('ZXing-biblioteket för C++ (biblioteksfiler)', ['ZXing-C++ (”zebra crossing”) är ett bibliotek med öppen källkod för bearbetning av endimensionella och tvådimensionella streckkodsbilder i flera format, implementerat i C++.', 'Det porterades ursprungligen från Java-biblioteket ZXing men har utvecklats vidare och innehåller nu många förbättringar av körtid och detekteringsprestanda. Det kan både läsa och skriva streckkoder i flera format, bland annat QR Code, DataMatrix, Aztec, PDF417, EAN/UPC, DataBar, Code 39, Code 93, Code 128, Codabar och ITF.', 'Detta paket tillhandahåller biblioteksfiler för zxing-cpp.'])}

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
