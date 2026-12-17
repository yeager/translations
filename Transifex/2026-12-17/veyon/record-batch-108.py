import json
from pathlib import Path
P=Path(__file__).parent
b=json.loads((P/'review-batch-108.json').read_text());r=json.loads((P/'review-batch-108-readback.json').read_text())['records']
assert len(b)==len(r)==20 and all(x['source']==y['source'] and y['target']=={'other':x['target']} for x,y in zip(b,r))
p=P/'reviewed-rows-all.json';d={x['resource_string_id']:x for x in json.loads(p.read_text())}
for x,y in zip(b,r): d[x['resource_string_id']]={'project':'veyon','resource':x['resource'],'global_row':x['row'],'resource_row':x['resource_row'],'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':x['source'],'old_target':x['old'],'reviewed_target':{'other':x['target']},'review_status':'corrected-and-readback-confirmed' if x['changed'] else 'reviewed-and-readback-confirmed','row_by_row_reviewed':True,'review_note':x['basis'],'api_readback':y['target'],'reviewed_on':'2026-12-17'}
assert len(d)==3613
p.write_text(json.dumps(list(d.values()),ensure_ascii=False,indent=2)+'\n');(P/'reviewed-rows-108.json').write_text(json.dumps([d[x['resource_string_id']] for x in b],ensure_ascii=False,indent=2)+'\n')
pr=json.loads((P/'review-progress.json').read_text());pr['reviewed_rows']=3613;pr['remaining_rows']=2719;pr['resources_reviewed']['o:veyon-solutions:p:veyon:r:veyon_4_10']=760;pr['api_readback_confirmed_corrections']+=sum(x['changed'] for x in b);pr['last_updated']='2026-12-17';(P/'review-progress.json').write_text(json.dumps(pr,ensure_ascii=False,indent=2)+'\n')
(P/'README.md').write_text(f'''# Veyon Swedish review (2026-12-16 onward)

Fresh Transifex API inventory contains 6,332 Swedish rows across nine resources. Row-by-row review has covered {pr['reviewed_rows']} rows; {pr['remaining_rows']} remain. The Add-ons resources, admin manual, manual index and 300-row user manual are complete. In the 1,140-row Veyon 4.10 application resource, the first 760 rows are now reviewed.

{pr['api_readback_confirmed_corrections']} corrected targets are confirmed by API readback. Batches 062–070 reviewed user-manual rows 131–300 (170/170 API readback; 96 target corrections). Batches 071–108 reviewed the first 760 Veyon 4.10 application strings (760/760 API readback; {34+14+15+20+16+13+11+10+15+8+12+18+7+12+10+13+12+9+12+8+8+10+11+9+11+15+10+11+17+14+8+12+13} target corrections). All batches had zero terminal-punctuation mismatches. l10n-lint and svlang checks are clean. The broad punctuation-mismatch check was skipped in batch 067 because it reports internal punctuation rewritten correctly in Swedish; the dedicated terminal rule was run separately.

Review rows and coverage are recorded in `reviewed-rows-all.json` and `review-progress.json`. Tool reports and API readbacks for each batch are retained here. The canonical translation memory is `sv-transifex-veyon.tmx` in the root of `yeager/swedish-tm`.
''')
print(json.dumps({'reviewed_rows':pr['reviewed_rows'],'remaining_rows':pr['remaining_rows'],'confirmed_corrections':pr['api_readback_confirmed_corrections']}))
