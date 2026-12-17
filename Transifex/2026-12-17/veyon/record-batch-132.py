import json,xml.etree.ElementTree as ET
from pathlib import Path
P=Path(__file__).parent;rows=json.loads((P/'review-batch-132.json').read_text());rb=json.loads((P/'review-batch-132-readback.json').read_text())['records'];assert len(rows)==len(rb)==35
p=P/'reviewed-rows-all.json';allr=json.loads(p.read_text());by={x['resource_string_id']:x for x in allr};assert len(by)==6193,len(by)
for x,y in zip(rows,rb):
 assert x['resource_string_id']==y['resource_string_id'] and x['source']==y['source'] and x['target']==y['target'];changed=x['old']!=x['target'];rec={k:x[k] for k in ('global_row','resource_row','resource','context','resource_string_id','translation_id','source')};rec.update({'row':x['global_row'],'reviewed_target':x['target'],'review_status':'corrected-and-readback-confirmed' if changed else 'reviewed-and-readback-confirmed','reviewed_on':'2026-12-17','api_readback':y['target'],'basis':x['review_basis']});by[x['resource_string_id']]=rec
assert len(by)==6228,len(by);p.write_text(json.dumps(list(by.values()),ensure_ascii=False,indent=2)+'\n');(P/'reviewed-rows-132.json').write_text(json.dumps([by[x['resource_string_id']] for x in rows],ensure_ascii=False,indent=2)+'\n')
pr=json.loads((P/'review-progress.json').read_text());pr['reviewed_rows']=6228;pr['remaining_rows']=104;pr['resources_reviewed']['o:veyon-solutions:p:veyon:r:veyon_50']=1027;pr['api_readback_confirmed_corrections']+=sum(x['old']!=x['target'] for x in rows);pr['last_updated']='2026-12-17';(P/'review-progress.json').write_text(json.dumps(pr,ensure_ascii=False,indent=2)+'\n')
TM=Path('/home/yeager/.codex/worktrees/0ad-review/swedish-tm/sv-transifex-veyon.tmx');ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace');tree=ET.parse(TM);root=tree.getroot();body=root.find('.//body');tus={x.get('tuid'):x for x in root.findall('.//tu')};ns={'xml':'http://www.w3.org/XML/1998/namespace'}
for x in rows:
 uid=x['resource_string_id']+':l:sv';tu=tus.get(uid)
 if tu is None:tu=ET.SubElement(body,'tu',{'tuid':uid});tus[uid]=tu
 for typ,val in [('project','Transifex:Veyon'),('resource','veyon_50'),('source-string-id',x['resource_string_id']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-17')]:
  prop=next((z for z in tu.findall('prop') if z.get('type')==typ),None)
  if prop is None:prop=ET.SubElement(tu,'prop',{'type':typ})
  prop.text=val
 se=tu.find("tuv[@xml:lang='en']/seg",ns);te=tu.find("tuv[@xml:lang='sv']/seg",ns)
 if se is None:se=ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'}),'seg')
 if te is None:te=ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'}),'seg')
 se.text=x['source'].get('other','');te.text=x['target'].get('other','')
tree.write(TM,encoding='utf-8',xml_declaration=True)
(P/'README.md').write_text(f'''# Veyon Swedish review (2026-12-16 onward)\n\nFresh Transifex API inventory contains 6,332 Swedish rows across nine resources. Row-by-row review has covered {pr['reviewed_rows']} rows; {pr['remaining_rows']} remain. Add-ons, admin manual, manual index, user manual, Veyon 4.10 (1,140 rows) and Veyon 4.11 (1,208 rows) are reviewed. Veyon 5.0 has {pr['resources_reviewed']['o:veyon-solutions:p:veyon:r:veyon_50']} of 1,131 rows reviewed: 922 exact reviewed-memory matches were reused and read back; 105 unique rows were translated and read back. Another 104 unique rows remain.\n\n{pr['api_readback_confirmed_corrections']} corrected targets are confirmed by API readback. Reused-memory batches 129 had zero terminal-punctuation mismatches and zero l10n-lint warnings. Unique batches 130–132 had zero terminal-punctuation mismatches, zero l10n-lint warnings, and no svlang writing-rule or anglicism findings. Retroactive LDAP-tree terminology corrections were submitted and read back across the affected 4.10, 4.11 and 5.0 rows.\n\nReview rows and coverage are recorded in `reviewed-rows-all.json` and `review-progress.json`. Tool reports and API readbacks for each batch are retained here. The canonical translation memory is `sv-transifex-veyon.tmx` in the root of `yeager/swedish-tm`.\n''')
print(json.dumps({'reviewed_rows':pr['reviewed_rows'],'remaining_rows':pr['remaining_rows'],'resource_50_reviewed':1027,'confirmed_corrections':pr['api_readback_confirmed_corrections']}))
