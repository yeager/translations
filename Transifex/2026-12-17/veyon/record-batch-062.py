import json
from pathlib import Path
from datetime import date
P=Path(__file__).parent
batch=json.loads((P/'review-batch-062.json').read_text())
read=json.loads((P/'review-batch-062-readback.json').read_text())['records']
assert len(batch)==20 and len(read)==20
assert all(x['source']==y['source'] and y['target']=={'other':x['target']} for x,y in zip(batch,read))
allp=P/'reviewed-rows-all.json'; allrows=json.loads(allp.read_text()); indexed={x['resource_string_id']:x for x in allrows}
for x,y in zip(batch,read):
 indexed[x['resource_string_id']]={'project':'veyon','resource':x['resource'],'global_row':x['row'],'resource_row':x['resource_row'],'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':x['source'],'old_target':x['old'],'reviewed_target':{'other':x['target']},'review_status':'corrected-and-readback-confirmed' if x['old'].get('other')!=x['target'] else 'reviewed-and-readback-confirmed','row_by_row_reviewed':True,'review_note':x['basis'],'api_readback':y['target'],'reviewed_on':'2026-12-17'}
assert len(indexed)==2703, len(indexed)
allp.write_text(json.dumps(list(indexed.values()),ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-rows-062.json').write_text(json.dumps([indexed[x['resource_string_id']] for x in batch],ensure_ascii=False,indent=2)+'\n')
prog=json.loads((P/'review-progress.json').read_text()); prog['reviewed_rows']=2703;prog['remaining_rows']=3629;prog['resources_reviewed']['o:veyon-solutions:p:veyon:r:user-manual']=150;prog['api_readback_confirmed_corrections']+=sum(x['old'].get('other')!=x['target'] for x in batch);prog['last_updated']='2026-12-17';(P/'review-progress.json').write_text(json.dumps(prog,ensure_ascii=False,indent=2)+'\n')
(P/'README.md').write_text(f'''# Veyon Swedish review (2026-12-16 onward)\n\nFresh Transifex API inventory contains 6,332 Swedish rows across nine resources. Row-by-row review has covered {prog['reviewed_rows']} rows; {prog['remaining_rows']} remain. The Add-ons resources, admin manual and manual index are complete. In the 300-row user manual, the first 150 rows are now reviewed.\n\n{prog['api_readback_confirmed_corrections']} corrected targets are confirmed by API readback. Batch 062 reviewed user-manual rows 131–150: 20/20 API readback confirmed, 16 target corrections, zero punctuation mismatches, zero l10n-lint warnings, and no svlang writing-rule or anglicism findings. Hunspell flags only markup and technical tokens in this batch.\n\nReview rows and coverage are recorded in `reviewed-rows-all.json` and `review-progress.json`. Tool reports and API readback for each batch are retained here. The canonical translation memory is `sv-transifex-veyon.tmx` in the root of `yeager/swedish-tm`.\n''')
print(json.dumps({'reviewed_rows':prog['reviewed_rows'],'remaining_rows':prog['remaining_rows'],'confirmed_corrections':prog['api_readback_confirmed_corrections']}))
