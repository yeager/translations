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
EXPECTED_SOURCE = {'libbluray4': '053295d9cc1bd7120c424bdf41fe5907a33fccffef2f57106e9cb06435de8899', 'libavutil-dev': 'b4449a88d1e06e3a063ab5cda8112e040f32a94bc261cb60ed7feb2edc79195e', 'smokeping': '31b9a492d585fb874b3b67bd96af877a4ac0592bccfe90172b8f0e708a33b24d', 'light': 'e36ccfc32c291d03c94ad327a10eb1549c0c91d42871f47d2fdeba5083a570e2', 'slurmd': 'c597bf1ffff944ac7609dd16410dbdf50ab7caf5eebc9b53d3e9cfc2ba4861fa', 'gcc-arm-none-eabi': 'c54198fd745672ef0079e6881cb0e1e879561fcf6711933f24480b9f2e1bd1ff'}  # gitleaks:allow (public source hashes)
TEXT = {'libbluray4': ['Bibliotek för uppspelning av Blu-ray-skivor (delat bibliotek)', ['libbluray är ett bibliotek med öppen källkod för uppspelning av Blu-ray-skivor i mediespelare som VLC eller MPlayer. Detta forskningsprojekt utvecklas av ett internationellt team av utvecklare från Doom9. libbluray integrerar navigering, tolkning av spellistor, menyer och BD-J.', 'Observera att de flesta kommersiella Blu-ray-skivor begränsas av teknikerna AACS eller BD+ och att detta bibliotek inte räcker för att spela upp dem.', 'Detta paket tillhandahåller det delade biblioteket.']], 'libavutil-dev': ['FFmpeg-bibliotek med funktioner som förenklar programmering – utvecklingsfiler', ['FFmpeg är ett ledande multimedieramverk som kan avkoda, koda, transkoda, muxa, demuxa, strömma, filtrera och spela upp nästan allt som människor och maskiner har skapat. Det stöder allt från de mest obskyra gamla formaten till de allra senaste.', 'Detta är ett hjälpbibliotek som underlättar portabel multimedieprogrammering. Det innehåller säkra, portabla strängfunktioner, slumptalsgeneratorer, datastrukturer, ytterligare matematiska funktioner, kryptografi och multimedierelaterade funktioner, som uppräkningar för pixel- och samplingsformat. Det är inte ett bibliotek för kod som behövs av både libavcodec och libavformat. Målet är att biblioteket ska vara modulärt, litet, effektivt och användbart.', 'Detta paket innehåller utvecklingsfilerna.']], 'smokeping': ['System för loggning och grafisk visning av latens', ['SmokePing består av en demontjänst som organiserar latensmätningarna och ett CGI-program som visar graferna.', 'Med SmokePing kan du mäta latens och paketförlust i ditt nätverk. SmokePing använder RRDtool för att lagra data långsiktigt och rita grafer som ger aktuell information om varje nätverksanslutnings tillstånd.']], 'light': ['Styr skärmens bakgrundsbelysning och lysdioder', ['Light är ett verktyg för att styra skärmens ljusstyrka i lätta skrivbordsmiljöer eller fönsterhanterare som saknar medföljande program för detta ändamål.', 'De flesta moderna bärbara datorer har gått ifrån maskinvarustyrd ljusstyrka och kräver programvarustyrning. Light fungerar där annan programvara har visat sig opålitlig, till exempel xbacklight. Det kan till och med användas från konsolen eftersom det inte är beroende av X.', 'Light har funktioner för att ställa in en lägsta ljusstyrka samt spara och återställa ljusstyrkan vid omstart och uppstart.']], 'slurmd': ['Demon för beräkningsnoder i Slurm', ['Slurm Workload Manager är ett system med öppen källkod för hantering av klusterresurser och schemaläggning av jobb. Det strävar efter att vara enkelt, skalbart, portabelt, feltolerant och oberoende av sammankopplingsteknik. Detta paket innehåller demonen för beräkningsnoder, slurmd.']], 'gcc-arm-none-eabi': ['GCC-korskompilerare för ARM Cortex-R/M', ['C- och C++-kompilator för körning direkt på hårdvaran för inbyggda ARM-kretsar med Cortex-M- och Cortex-R-processorer. Detta paket bygger på GNU:s ARM-verktygskedja som tillhandahålls av ARM.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
