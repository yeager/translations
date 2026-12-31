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
EXPECTED_SOURCE = {'native-architecture': '247e1cf1758250781df32a0e5f96ee73e73ebff6d3ef13312a1e80024b7ec1cc', 'libmikmod3': 'c19cf346038ddb8b829b0ddc596600fe50f52b60cc605cd778637a2eabc11de1', 'libsixel1': '2236f782231f9adf3722c433ee4c54115568ce1259117542272867c59ddafd36'}
TEXT = {'native-architecture': ['deklarativ begränsning till systemets ordinarie arkitektur', ['Detta är ett metapaket som endast kan tillgodose ett beroende för systemets ordinarie arkitektur. Systemets ordinarie arkitektur definieras som arkitekturen för dpkg-paketet enligt Multi-Arch-specifikationen. Genom att vara beroende av native-architecture kan ett klientpaket förhindra installation för en annan arkitektur.']], 'libmikmod3': ['Bärbart ljudbibliotek', ['Det här bibliotek kan spela upp både samplade ljud och modulfiler och skrevs ursprungligen av Jean-Paul Mikkers (MikMak) för DOS. Det har sedan dess modifierats av många och fungerar nu på många olika Unix-varianter.', 'Det stöder OSS-, ALSA-, SDL- och PulseAudio-utgångar och kan även skriva till disk i formaten raw, WAV och AIFF.', 'Följande filformat stöds: mod, stm, s3m, mtm, xm och it.']], 'libsixel1': ['implementation av DEC SIXEL-grafikkodek (körningsbibliotek)', ['SIXEL är ett av bildformaten för skrivar- och terminalbilder som introducerades av Digital Equipment Corp. (DEC). Dess dataschema representeras som en terminalvänlig escape-sekvens. För att visa en SIXEL-bildfil behöver du bara ”cat” den till terminalen.', 'Paketet innehåller körningsbiblioteket.']]}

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
