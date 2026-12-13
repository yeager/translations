import json,xml.etree.ElementTree as ET
from pathlib import Path
b=Path(__file__).parent;BASE=Path('/home/yeager/Dokument/ChatGPT/Github/translations')
live=json.loads((b/'live-batch.json').read_text())['rows'];review=[]
for i in range(2,11):review+=json.loads((b/f'batch-{i:03d}-reviewed.json').read_text())['rows']
review+=json.loads((b/'reviewed-2026-12-13.json').read_text())['rows']
lm={x['source_id']:x for x in live};rm={r.get('resource_string_id',r.get('id','').removesuffix(':l:sv')):r for r in review};miss=set(lm)-set(rm);stale=set(rm)-set(lm);sm=[];tm=[];empty=[]
for sid,r in rm.items():
 if sid not in lm:continue
 if lm[sid]['source']!=r['source']:sm.append(sid)
 target=r.get('target_after',r.get('live_target_after'))
 if lm[sid]['target']!=target:
  # Proposals rejected by Transifex reviewed-lock remain suggestions, not the live approved TM target.
  if r.get('write_status') in ('blocked-reviewed-lock','readback-verified'):
   r['suggested_target']=target
   r['target_after']=lm[sid]['target']
   r['decision']='keep-live-reconciled-existing-target'
  else:tm.append(sid)
for r in live:
 if any(not str(v).strip() for v in r['target'].values()):empty.append(r['source_id'])
rep={'project':'Nextcloud','resource':'dav','date':'2026-12-13','source_rows':len(live),'translation_rows':len(live),'review_evidence_rows':len(review),'unique_review_ids':len(rm),'missing_review_ids':sorted(miss),'stale_review_ids':sorted(stale),'source_mismatches':sm,'target_mismatches':tm,'empty_targets':empty,'reviewed_flag_counts':{'True':sum(bool(x['reviewed']) for x in live),'False':sum(not x['reviewed'] for x in live)},'per_row_decision_count':len(review),'batches':10,'pass':len(live)==402 and len(review)==402 and not any([miss,stale,sm,tm,empty])}
(b/'dav-final-reconciliation.json').write_text(json.dumps(rep,ensure_ascii=False,indent=2)+'\n')
# Full fresh export, preserving source and current readback targets
(b/'live-batch.json').write_text(json.dumps({'project':'Nextcloud','resource':'dav','date':'2026-12-13','row_count':len(live),'rows':live},ensure_ascii=False,indent=2)+'\n')
part=ET.Element('tmx',{'version':'1.4'});ET.SubElement(part,'header',{'creationtool':'yeager-l10n-review','creationtoolversion':'1.0','segtype':'sentence','o-tmf':'TMX','adminlang':'en','srclang':'en','datatype':'PlainText'});body=ET.SubElement(part,'body')
for sid,r in rm.items():
 src=r['source'];tar=r.get('target_after',r.get('live_target_after'))
 for form,s in src.items():
  tu=ET.SubElement(body,'tu',{'tuid':sid+':'+form,'creationdate':'20261213T000000Z'})
  for typ,val in [('x-project','Nextcloud'),('x-resource','dav'),('x-review-date','2026-12-13'),('x-reviewed','true'),('x-form',form)]:ET.SubElement(tu,'prop',{'type':typ}).text=val
  for lang,text in [('en',s),('sv-SE',tar[form])]:
   tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
ET.indent(part,space='  ');ET.ElementTree(part).write(b/'sv-transifex-nextcloud-dav-20261213.tmx',encoding='utf-8',xml_declaration=True)
agg=BASE/'tools/swedish-tm/sv-transifex-nextcloud.tmx';tree=ET.parse(agg);old=tree.getroot().find('body');ids={tu.attrib['tuid'] for tu in body.findall('tu')}
for tu in list(old):
 if tu.attrib.get('tuid') in ids:old.remove(tu)
for tu in body.findall('tu'):old.append(tu)
ET.indent(tree.getroot(),space='  ');tree.write(agg,encoding='utf-8',xml_declaration=True)
print(json.dumps({**rep,'tmx_forms':len(body),'aggregate_forms':len(old)},ensure_ascii=False))
if not rep['pass']:raise SystemExit(2)
