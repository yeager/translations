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
EXPECTED_SOURCE = {'git-email': '99b2518f2b8b24b81f8be450132d448b3047bb98a15d04ec7eb474a20d764837', 'libgnuradio-funcube3.10.0': 'f32f440df14a5493a5d842d2d4cf792916e2c6b3f72622aa20f0c9af206c39b4', 'libgnuradio-uhd3.10.12': 'f6e9cc9eb8944eb84a6866a5b6459e1d33038ddd142b8e58dc62af61e9e42441'}  # gitleaks:allow - public source SHA256
TEXT = {'git-email': ('snabbt, skalbart distribuerat versionshanteringssystem (e-posttillägg)', ['Git är ett populärt versionshanteringssystem utformat för att hantera mycket stora projekt snabbt och effektivt. Det används av många välkända projekt med öppen källkod, framför allt Linuxkärnan.', 'Git hör till kategorin distribuerade källkodshanteringsverktyg. Varje arbetskatalog i Git är ett fullständigt arkiv med fullständiga möjligheter att spåra revisioner, oberoende av nätverksåtkomst eller en central server.', 'Detta paket tillhandahåller programmet git-send-email för att skicka serier av e-postmeddelanden med patchar.']), 'libgnuradio-funcube3.10.0': ('styrenhet för Funcube Dongle för GNU Radio (körbibliotek)', ['Stöd för maskinvara för mjukvaruradio med fcdproplus, som tillhandahåller samplade RF-IQ-data som en ström av stereoljud via USB. Styrning sker via USB HID-protokollet.', 'Både Funcube Dongle och Funcube Dongle Pro+ stöds av detta paket.', 'Detta paket tillhandahåller ett delat bibliotek.']), 'libgnuradio-uhd3.10.12': ('GNU Radio-funktioner för universella maskinvarudrivrutiner', ['GNU Radios gränssnitt till UHD-biblioteket för att ansluta till och sända och ta emot data med Ettus Research, LLC:s produktserie, inklusive familjen USRP av radioenheter.', 'Ingår i huvudbygget av GNU Radio.'])}

TEXT['libgnuradio-uhd3.10.12'][1][:] = [' '.join(TEXT['libgnuradio-uhd3.10.12'][1])]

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
