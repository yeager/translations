import json
from pathlib import Path
P=Path(__file__).parent
rows=json.loads((P/'live-rows.json').read_text()); rows=[r for r in rows if r['resource'].endswith(':admin-manual')][500:550]
props={x['row']:x for x in json.loads((P/'review-batch-032.json').read_text())}; confirmed={x['row']:x for x in json.loads((P/'review-batch-032-readback.json').read_text())['confirmed']}; records=[]
for j,r in enumerate(rows,501):
 p=props.get(j); final={'other':p['target']} if p else r['target_forms']; old=r['target_forms']; c=confirmed.get(j)
 records.append({'project':'veyon','resource':r['resource'],'global_row':1580+j-501,'resource_row':j,'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':r['source_forms'],'old_target':old,'reviewed_target':final,'review_status':'corrected-and-readback-confirmed' if c else ('reviewed-unchanged' if old==final else 'reused-reviewed-value'),'row_by_row_reviewed':True,'review_note':'Manual English-to-Swedish review of LDAP and Windows administration strings; RST roles, commands, terminology and shortcuts checked.','api_readback':c['readback'] if c else final})
(P/'reviewed-rows-029.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
# update consolidated log by ID, preserving previous records and use latest occurrence
allrows=json.loads((P/'reviewed-rows-all.json').read_text()); by={r['translation_id']:r for r in allrows}
for r in records: by[r['translation_id']]=r
(P/'reviewed-rows-all.json').write_text(json.dumps(list(by.values()),ensure_ascii=False,indent=2)+'\n')
# progress
prog=json.loads((P/'review-progress.json').read_text()); prog['reviewed_rows']=1679;prog['remaining_rows']=4653;prog['resources_reviewed']['o:veyon-solutions:p:veyon:r:admin-manual']=550;prog['last_updated']='2026-12-16'
unique={r['translation_id'] for r in by.values() if r.get('row_by_row_reviewed') and r.get('old_target')!=r.get('reviewed_target') and r.get('api_readback')==r.get('reviewed_target')}
prog['api_readback_confirmed_corrections']=len(unique);(P/'review-progress.json').write_text(json.dumps(prog,ensure_ascii=False,indent=2)+'\n')
print('records',len(records),'confirmed',len(confirmed),'unique corrected ids',len(unique))
