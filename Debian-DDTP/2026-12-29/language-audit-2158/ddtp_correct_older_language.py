#!/usr/bin/env python3
"""Correct explicitly identified older Swedish revisions."""
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,correct_one,append,review_count
from ddtp_queue_review_corrected import canon,queue_item
from ddtp_promote_workbench import wrap
from ddtp_send_parallel import validate,verify_description
from ddtp_surface_language import issues
from ddtp_workbench_semantic_stage import compare_draft_group,source_held
from ddtp_content_scope import requires_scope_review

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-older-language-correction-001.json'
LOG=BATCH.with_suffix('.jsonl')
SEM=ROOT/'DDTP-older-language-correction-001-semantic.json'
FIXES={
'libaprutil1t64':('Verktygsbibliotek för Apache Portable Runtime',[
 'APR är Apaches Portable Runtime Library, ett stödbibliotek som ger ett förutsägbart och enhetligt gränssnitt till underliggande plattformsspecifika implementationer.',
 'APR Util är ett verktygsbibliotek byggt ovanpå APR som bland annat ger åtkomst till databaser och tolkning av XML.']),
'python3-tblib':('Python 3-bibliotek för hantering av stackspårningar',[
 'Biblioteket gör det möjligt att serialisera stackspårningar med pickle så att de kan skickas mellan processer. De resulterande objekten saknar vissa attribut, såsom variabler, men det går att kasta undantag med spårningarna eller skriva ut dem.']),
'rocminfo':('ROCm-program för att rapportera systeminformation',[
 'rocminfo ger information om HSA-systemets attribut och agenter. Det här paketet ingår i AMD:s ROCm-programvarustack.']),
'just':('Spara och kör projektspecifika kommandon',[
 'just kör kommandon från en konfigurationsfil som liknar en Makefile, men kommandona kan skrivas på valfritt språk.',
 'Jämfört med make har just bland annat inget .PHONY, fungerar över flera plattformar, ger detaljerade felutskrifter och erbjuder komplettering på kommandoraden för vanliga skal.']),
'r-cran-fansi':('Strängfunktioner som hanterar ANSI-styrsekvenser',[
 'Motsvarigheter till R:s stränghanteringsfunktioner som tar hänsyn till effekterna av ANSI-styrsekvenser för textformatering.']),
'r-cran-hms':('Formaterade klockslag i GNU R',[
 'Det här GNU R-paketet implementerar en S3-klass för att lagra och formatera klockslag, baserad på klassen ”difftime”.'])
}

def main():
 if LOG.exists():raise RuntimeError('Prior writes require reconciliation')
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('yeager'):raise RuntimeError('Yeager session required')
 from ddtp_batch_paths import archive_batches
 saved={(r['package'],r.get('source_sha256'),r.get('candidate_sha256'))
        for r in map(json.loads,(ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines())
        if r.get('status')=='saved_verified'}
 originals={}
 for path in archive_batches(ROOT):
  for r in json.loads(path.read_text()):
   if r['package'] in FIXES and (r['package'],r['source_sha256'],candidate_sha(r)) in saved:
    originals[r['package']]=r
 rows=[];counts={}
 for name,(short,paras) in FIXES.items():
  prior=originals[name];q=queue_item(client,name)
  if not q:print(name,'not pending',flush=True);continue
  p=client.get_review_page(name)
  if (p['owner']!='yeager' or canon(p['short_orig'])!=canon(prior['original_short'])
      or canon(p['long_orig'])!=canon(prior['original_long'])
      or canon(p['short_trans'])!=canon(prior['candidate_short'])
      or canon(p['long_trans'])!=canon(prior['candidate_long'])):
   print(name,'revision changed; deferred',flush=True);continue
  row=dict(package=name,original_short=p['short_orig'],original_long=p['long_orig'],
   source_sha256=sha(p['short_orig'],p['long_orig']),
   translation_sha256=sha(p['short_trans'],p['long_trans']),
   candidate_short=short,candidate_long='\n .\n'.join(map(wrap,paras)),
   language_checked=True,advisory_only=True)
  if (source_held(row) or requires_scope_review(row['original_short'],row['original_long'])
      or issues(row)):raise ValueError(name+': source or language gate')
  validate(row);rows.append(row);counts[name]=review_count(q.get('note'))
  time.sleep(15)
 if not rows:return
 BATCH.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 report=BATCH.with_name(BATCH.stem+'-alla-granskningar.json')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(BATCH)],check=True)
 qa=json.loads(report.read_text())
 if qa['batch_sha256']!=hashlib.sha256(BATCH.read_bytes()).hexdigest():
  raise ValueError('Stale QA')
 checks={r['package']:r for r in qa['rows']}
 jobs=[(r,BATCH.name) for r in rows if checks[r['package']]['all_five_reports_current']
       and not checks[r['package']]['lint_errors']
       and checks[r['package']]['candidate_sha256']==candidate_sha(r)]
 results=compare_draft_group(jobs) if jobs else []
 SEM.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 by_name={r['package']:r for r in results}
 for row in rows:
  name=row['package'];e=by_name.get(name,{})
  if e.get('status')!='compared' or e.get('candidate_sha256')!=candidate_sha(row):
   print(name,'comparison needs check',flush=True);continue
  desc=verify_description(row,delay=15);time.sleep(15)
  base=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
            description_id=desc,account='yeager')
  append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
  try:
   result=correct_one(client,'yeager',row,owner_edit=True,expected_owner='yeager',
                      expected_review_count=counts[name])
   append(LOG,dict(base,**result,timestamp=time.time()))
   print(name,result['status'],flush=True)
  except Exception as exc:
   append(LOG,dict(base,status='needs_check',error_type=type(exc).__name__,timestamp=time.time()))
   print(name,'needs_check',type(exc).__name__,flush=True)
  time.sleep(15)
if __name__=='__main__':main()
