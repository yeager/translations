#!/usr/bin/env python3
"""Correct explicitly identified untranslated revisions from batch 473."""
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
BATCH=ROOT/'DDTP-batch473-fix-correction-001.json'
LOG=BATCH.with_suffix('.jsonl')
SEM=ROOT/'DDTP-batch473-fix-correction-001-semantic.json'
FIXES={
 'r-cran-tensor':('Tensorprodukt av arrayer i GNU R',[
  'Tensorprodukten av två arrayer kan betraktas som en yttre produkt där vissa dimensioner slås samman genom summering längs lämpliga diagonaler.']),
 'r-cran-goftest':('Klassiska anpassningstest för univariata fördelningar i GNU R',[
  'Detta R-paket tillhandahåller Cramer–von Mises- och Anderson–Darling-test av hur väl kontinuerliga univariata fördelningar passar data, med hjälp av effektiva algoritmer.']),
 'node-d3-collection':('Praktiska datastrukturer för element med strängnycklar',[
  'En vanlig datatyp i JavaScript är den associativa arrayen, eller enklare uttryckt objektet, som har en uppsättning namngivna egenskaper. Standardmekanismen för att iterera över nycklarna (eller egenskapsnamnen) i en associativ array är for…in-slingan. Observera dock att iterationsordningen är odefinierad.',
  'D3 tillhandahåller flera metoder för att konvertera associativa arrayer till vanliga arrayer med numeriska index.',
  'Node.js är en händelsebaserad JavaScript-motor på serversidan.']),
 'r-cran-webutils':('Verktygsfunktioner för att utveckla webbapplikationer',[
  'Tolkar data i HTTP-förfrågningar i formaten application/json, multipart/form-data eller application/x-www-form-urlencoded. Innehåller exempel på hur man tar emot och tolkar HTML-formulärdata i R med antingen "httpuv" eller "Rhttpd".'])
}

def main():
 if LOG.exists():raise RuntimeError('Prior writes require reconciliation')
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('yeager'):raise RuntimeError('Yeager session required')
 originals={r['package']:r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-473.json').read_text())}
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
