import json,xml.etree.ElementTree as ET
from pathlib import Path
P=Path(__file__).parent;api=json.loads((P/'api-current.json').read_text())['rows'];idx={x['resource_string_id']:i for i,x in enumerate(api,1)};batch=json.loads((P/'review-batch-002.json').read_text());rb=json.loads((P/'review-batch-002-readback.json').read_text());assert len(batch)==50 and rb['confirmed']==50 and not rb['remaining_differences']
file=P/'reviewed-rows-all.json';allr=json.loads(file.read_text());seen={x['resource_string_id'] for x in allr};assert len(seen)==1720
new=[]
for x,y in zip(batch,rb['records']):
 a=api[idx[x['resource_string_id']]-1];assert x['source']==y['source']==a['source'] and x['target']==y['target']==a['target'];assert x['resource_string_id'] not in seen;seen.add(x['resource_string_id']);n={'row':idx[x['resource_string_id']],'resource_row':idx[x['resource_string_id']],'resource':x['resource'],'context':x['context'],'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':x['source'],'reviewed_target':x['target'],'review_status':'corrected-and-readback-confirmed' if x['old']!=x['target'] else 'reviewed-and-readback-confirmed','reviewed_on':'2026-12-17','api_readback':y['target'],'basis':x['review_basis']};new.append(n)
allr+=new;allr.sort(key=lambda x:x['row']);assert len(allr)==1770;file.write_text(json.dumps(allr,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-rows-002.json').write_text(json.dumps(new,ensure_ascii=False,indent=2)+'\n')
manual=sum(x['review_status']!='previously-reviewed-exact-source-target-match' for x in allr);exact=sum(x['review_status']=='previously-reviewed-exact-source-target-match' for x in allr);empty=sum(not isinstance(x.get('target'),dict) or not any(x['target'].values()) for x in api)
pr={'project':'Audacity','resource':'o:audacity:p:audacity:r:audacity4','language':'sv','total_rows':len(api),'reviewed_rows':len(allr),'remaining_rows':len(api)-len(allr),'manual_rows_reviewed':manual,'exact_reviewed_tm_rows_reused':exact,'manual_remaining_rows':len(api)-len(allr),'current_empty_targets':empty,'source_matched_target_deltas_queued':len(json.loads((P/'audacity3-match-deltas.json').read_text())),'row_by_row_review_complete':False,'api_readback_confirmed_corrections':sum(x['review_status']=='corrected-and-readback-confirmed' for x in allr),'last_updated':'2026-12-17'};(P/'review-progress.json').write_text(json.dumps(pr,ensure_ascii=False,indent=2)+'\n')
TM=Path('/home/yeager/.codex/worktrees/0ad-review/swedish-tm/sv-transifex-audacity-transifex.tmx');ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace');tree=ET.parse(TM);root=tree.getroot();body=root.find('.//body');tus={x.get('tuid'):x for x in root.findall('.//tu')};ns={'xml':'http://www.w3.org/XML/1998/namespace'}
for x in new:
 uid=x['resource_string_id']+':l:sv';tu=tus.get(uid)
 if tu is None:tu=ET.SubElement(body,'tu',{'tuid':uid});tus[uid]=tu
 for typ,val in [('project','Transifex:Audacity'),('resource','audacity4'),('context',x.get('context','')),('source-string-id',x['resource_string_id']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-17')]:
  prop=next((z for z in tu.findall('prop') if z.get('type')==typ),None)
  if prop is None:prop=ET.SubElement(tu,'prop',{'type':typ})
  prop.text=val
 se=tu.find("tuv[@xml:lang='en']/seg",ns);te=tu.find("tuv[@xml:lang='sv']/seg",ns)
 if se is None:se=ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'}),'seg')
 if te is None:te=ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'}),'seg')
 se.text=x['source'].get('other',x['source'].get('one',''));te.text=x['reviewed_target'].get('other','')
tree.write(TM,encoding='utf-8',xml_declaration=True)
(P/'README.md').write_text(f'''# Audacity 4 Swedish row review\n\nFresh Transifex API inventory for `o:audacity:p:audacity:r:audacity4` contains {len(api)} Swedish rows. {len(allr)} have been reviewed and API-readback verified; {len(api)-len(allr)} remain. This includes {exact} rows whose exact source and current target match the reviewed Audacity 3 PO, plus {manual} individually reviewed rows from the new untranslated queue.\n\nThe Audacity 4.0.2 release is current. The latest full API snapshot has {empty} empty targets. Batches 001–002 were submitted and read back; their terminal-punctuation checks are clean. Both batches had no svlang writing-rule or anglicism findings. Batch 001 has a documented internal punctuation exception in a long Nyquist error and a translator-credit length warning; no terminal-stop mismatch.\n\n`reviewed-rows-all.json` and `review-progress.json` track coverage. Batch artifacts include source, context, old target, reviewed target, API actions and readback. The Audacity Transifex TMX is kept at the root of `yeager/swedish-tm`.\n''')
print(json.dumps(pr))
