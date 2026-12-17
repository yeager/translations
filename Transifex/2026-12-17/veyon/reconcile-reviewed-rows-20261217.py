import json
from pathlib import Path
P=Path(__file__).parent
live=json.loads((P/'live-rows.json').read_text()); review=json.loads((P/'reviewed-rows-all.json').read_text()); batch=json.loads((P/'review-batch-048.json').read_text()); readback=json.loads((P/'review-batch-048-readback.json').read_text())['records']
by_id={x['resource_string_id']:x for x in live}
by_source={}
for x in live:by_source.setdefault((x['resource'],json.dumps(x['source_forms'],ensure_ascii=False,sort_keys=True)),[]).append(x)
fixes=[]
for x in review:
 key=(x['resource'],json.dumps(x['source'],ensure_ascii=False,sort_keys=True))
 current=by_id.get(x['resource_string_id'])
 if current is None or current['source_forms']!=x['source']:
  candidates=by_source.get(key,[])
  if len(candidates)!=1:raise RuntimeError('Source not uniquely mappable: '+repr(x['source'])[:200])
  new=candidates[0]
  if new['target_forms']!=x['reviewed_target']:raise RuntimeError('Current translation differs from prior reviewed target: '+new['resource_string_id'])
  fixes.append({'resource_row':x.get('resource_row'),'source':x['source'],'old_resource_string_id':x['resource_string_id'],'old_translation_id':x['translation_id'],'current_resource_string_id':new['resource_string_id'],'current_translation_id':new['translation_id'],'live_target_verified':new['target_forms']})
  x['historical_resource_string_id']=x['resource_string_id'];x['historical_translation_id']=x['translation_id']
  x['resource_string_id']=new['resource_string_id'];x['translation_id']=new['translation_id'];x['api_readback']=new['target_forms'];x['id_reconciliation']='Remapped by exact source and current resource; target confirmed in live API.'
 elif current['target_forms']!=x['reviewed_target']:
  raise RuntimeError('Current target differs for matched reviewed row: '+x['resource_string_id'])
# Append batch 048 with verified readback.
for row,rb in zip(batch,readback):
 if row['source']!=rb['source'] or {'other':row['target']}!=rb['target']:
  raise RuntimeError('Batch readback mismatch')
 src=row['source'];review.append({'project':'veyon','resource':row['resource'],'global_row':row['row'],'resource_row':row['resource_row'],'resource_string_id':row['resource_string_id'],'translation_id':row['translation_id'],'source':src,'old_target':row['old'],'reviewed_target':{'other':row['target']},'review_status':'corrected-and-readback-confirmed' if row['changed'] else 'reviewed-unchanged-readback-confirmed','row_by_row_reviewed':True,'review_note':row['basis'],'api_readback':rb['target'],'reviewed_on':'2026-12-17'})
review.sort(key=lambda x:x['global_row'])
if len(review)!=2449 or len({x['resource_string_id'] for x in review})!=2449:raise RuntimeError('Unexpected review total or duplicate IDs')
(P/'reviewed-rows-all.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(P/'id-reconciliation-2026-12-17.json').write_text(json.dumps({'reconciled_rows':len(fixes),'method':'exact resource + full source-form equality; current target independently matched reviewed target','records':fixes},ensure_ascii=False,indent=2)+'\n')
# Save updated summary.
progress=json.loads((P/'review-progress.json').read_text());progress.update({'reviewed_rows':2449,'remaining_rows':3883,'row_by_row_review_complete':False,'resources_reviewed':{**progress['resources_reviewed'],'o:veyon-solutions:p:veyon:r:admin-manual':1320},'api_readback_confirmed_corrections':1084,'last_updated':'2026-12-17','source_id_reconciliation':{'repaired_rows':len(fixes),'verified_current_targets':len(fixes),'note':'The previous consolidated file had 100 stale string-ID associations. Every one was remapped by exact source text and its current Transifex target was confirmed before the ID was repaired.'}})
(P/'review-progress.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n')
readme=(P/'README.md').read_text()
readme=readme.replace('2,429 rows have been reviewed and 3,903 remain.','2,449 rows have been reviewed and 3,883 remain.')
readme=readme.replace('across the review batches, 1,078 distinct translation entries have confirmed changes.','across the review batches, 1,084 distinct translation entries have confirmed changes.')
readme+='\nThe consolidated row archive was reconciled on 2026-12-17: 100 historical IDs had drifted from their source strings in the merged audit file. Each was mapped to the unique current resource string by exact source text, and the current Swedish target was verified against the reviewed decision before repairing the archive. Batch uploads now verify the live source as well as the old target before any write.\n'
(P/'README.md').write_text(readme)
print(json.dumps({'reconciled_ids':len(fixes),'reviewed_rows':len(review),'unique_ids':len({x['resource_string_id'] for x in review}),'remaining':progress['remaining_rows'],'rows_048':len(batch),'changed_048':sum(x['changed'] for x in batch)}))
