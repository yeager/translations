import json,pathlib,xml.etree.ElementTree as ET
p=pathlib.Path(__file__).parent
live=json.load(open(p/'pantry-live-joined.json'))
old=json.load(open('/home/yeager/.codex/worktrees/translations-review-publish/Transifex/2026-12-12/nextcloud/pantry/api-readback.json'))
review={}
for r in old:
 review[r['key_id']]={'source':r['source_forms'],'target':r['target_forms'],'evidence':'api-readback-2026-12-12'}
for n in range(1,27):
 for r in json.load(open(p/f'pantry-reviewed-batch-{n:03}.json'))['rows']:
  review[r['source_id']]={'source':r['source'],'target':r['target'],'evidence':f'batch-{n:03}'}
for name in ['pantry-retroactive-terminology-fixes.json','pantry-retroactive-plural-form-fixes.json']:
 for c in json.load(open(p/name))['changes']:
  review[c['source_id']]['target'].update(c['new'])
source_mismatches=[];target_mismatches=[];no_evidence=[];empty=[];forms=0; reviewed_forms=0
for r in live:
 sid=r['source_id']
 if sid not in review: no_evidence.append(sid);continue
 evidence=review[sid]
 if evidence['source']!=r['source']:source_mismatches.append({'id':sid,'evidence':evidence['source'],'live':r['source']})
 if evidence['target']!=r['target']:target_mismatches.append({'id':sid,'evidence':evidence['target'],'live':r['target']})
 forms+=len(r['source']);reviewed_forms+=len(evidence['source'])
 if any(not (str(v) or '').strip() for v in r['target'].values()):empty.append(sid)
root=ET.parse('/home/yeager/.codex/worktrees/nextcloud/swedish-tm/sv-transifex-nextcloud.tmx').getroot(); tus={tu.get('tuid'):tu for tu in root.find('body').findall('tu')}
tmx_missing=[];tmx_mismatches=[]
for r in live:
 for form,source in r['source'].items():
  tuid=r['translation_id']+':'+form;tu=tus.get(tuid)
  if tu is None:tmx_missing.append(tuid);continue
  val={tuv.get('{http://www.w3.org/XML/1998/namespace}lang'):tuv.findtext('seg','') for tuv in tu.findall('tuv')}
  if val.get('en')!=source or val.get('sv')!=r['target'].get(form):tmx_mismatches.append(tuid)
summary={'project':'Nextcloud','resource':'pantry','resource_id':'o:nextcloud:p:nextcloud:r:pantry','reviewed_at':'2026-12-14','live_rows':len(live),'live_forms':forms,'review_evidence_rows':len(review),'evidence_forms':reviewed_forms,'rows_without_evidence':no_evidence,'source_mismatches':source_mismatches,'target_mismatches':target_mismatches,'empty_target_rows':empty,'tmx_forms_missing':tmx_missing,'tmx_forms_mismatching':tmx_mismatches,'canonical_nextcloud_tmx_total_tus':len(tus),'retroactive_fixes':{'terminology_rows':2,'plural_strings':4,'plural_forms':8},'new_batch_rows':1010,'new_batch_forms':1058,'new_batch_changes_batch_001_to_025':256,'batch_026_rows':10,'batch_026_forms':12,'batch_026_changed_rows':4,'batch_026_api_patch_calls':5,'reviewed_flag_set':False,'complete':not (no_evidence or source_mismatches or target_mismatches or empty or tmx_missing or tmx_mismatches) and len(live)==1103 and forms==1154 and len(review)==1103}
assert summary['complete'],json.dumps(summary,ensure_ascii=False)
(p/'pantry-final-reconciliation.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:summary[k] for k in ['live_rows','live_forms','review_evidence_rows','evidence_forms','rows_without_evidence','source_mismatches','target_mismatches','empty_target_rows','tmx_forms_missing','tmx_forms_mismatching','complete']}))
