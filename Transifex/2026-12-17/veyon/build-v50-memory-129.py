import json
from collections import defaultdict
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
allr=json.loads((P/'reviewed-rows-all.json').read_text());seq=json.loads((P/'veyon-5_0-api-current.json').read_text())['rows'];live={x['resource_string_id']:x for x in json.loads((P/'live-rows.json').read_text())};delta411={x['resource_string_id'] for x in json.loads((P/'review-batch-128.json').read_text())};mem=defaultdict(list)
for x in allr:
 if x.get('review_status') in ('reviewed-and-readback-confirmed','corrected-and-readback-confirmed','previously-reviewed-match-current-api'):
  key=(x['resource_string_id'].rsplit(':s:',1)[-1],x.get('context',''),json.dumps(x.get('source'),ensure_ascii=False));mem[key].append(x)
rows=[];new=[]
for i,x in enumerate(seq,1):
 c=live[x['resource_string_id']];key=(x['resource_string_id'].rsplit(':s:',1)[-1],c.get('context',''),json.dumps(x['source'],ensure_ascii=False));cand=mem.get(key)
 if not cand:
  new.append({'resource_row':i,'global_row':5201+i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':c.get('context',''),'source':x['source'],'old':x['target']});continue
 prior=next((z for z in cand if z['resource'].endswith(':veyon_4_11') and z['resource_string_id'] in delta411),None)
 basis='Explicitly re-reviewed in Veyon 4.11 batch 128; reused for matching source ID and context.' if prior else 'Exact reviewed source-ID, source-text and UI-context match in the Veyon translation memory; reused to avoid duplicate review.'
 if prior is None:prior=next((z for z in cand if z['resource'].endswith(':veyon_4_10')),None)
 if prior is None:prior=cand[0]
 rows.append({'resource_row':i,'global_row':5201+i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':c.get('context',''),'source':x['source'],'old':x['target'],'target':prior['reviewed_target'],'basis':basis,'matched_resource':prior['resource'],'matched_resource_string_id':prior['resource_string_id'],'matched_target':prior['reviewed_target'],'changed':x['target']!=prior['reviewed_target']})
assert len(rows)==922 and len(new)==209,(len(rows),len(new))
(P/'review-batch-129.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(P/'veyon-5_0-unique-review.json').write_text(json.dumps(new,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-129-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in rows)+'\n');(P/'lint-129.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon 5.0 reused reviewed memory</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'].get('other',''))+'</translation></message>\n' for x in rows)+'</context></TS>\n')
print(json.dumps({'matched_reviewed_sources':len(rows),'unique_requires_row_review':len(new),'memory_targets_changed_in_5_0':sum(x['changed'] for x in rows),'memory_origin_4_11_delta':sum(x['matched_resource'].endswith(':veyon_4_11') for x in rows)}))
