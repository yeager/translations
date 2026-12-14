import json,pathlib,xml.etree.ElementTree as ET
p=pathlib.Path(__file__).parent;x=json.load(open(p/'password_policy-reviewed.json'));tm=pathlib.Path('/home/yeager/.codex/worktrees/nextcloud/swedish-tm/sv-transifex-nextcloud.tmx');tree=ET.parse(tm);root=tree.getroot();body=root.find('body');entries=0
for r in x['rows']:
 for form,source in r['source'].items():
  tuid=r['translation_id']+':'+form;tu=next((v for v in body.findall('tu') if v.get('tuid')==tuid),None)
  if tu is None:
   tu=ET.SubElement(body,'tu',tuid=tuid)
  props={a.get('type'):a for a in tu.findall('prop')}
  for k,v in [('x-project','Nextcloud'),('x-resource','password_policy'),('x-review-date','2026-12-14'),('x-reviewed','true')]:
   el=props.get(k)
   if el is None:el=ET.SubElement(tu,'prop',type=k)
   el.text=v
  for lang,text in [('en',source),('sv',r['target'][form])]:
   tuv=next((v for v in tu.findall('tuv') if v.get('{http://www.w3.org/XML/1998/namespace}lang')==lang),None)
   if tuv is None:tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang})
   seg=tuv.find('seg')
   if seg is None:seg=ET.SubElement(tuv,'seg')
   seg.text=text
  entries+=1
ET.indent(root,space='  ');tree.write(tm,encoding='utf-8',xml_declaration=True)
print('synced',entries,'forms into canonical Nextcloud TMX')
