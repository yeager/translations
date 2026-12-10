import json,xml.etree.ElementTree as ET
from pathlib import Path
D=Path('/home/yeager/.codex/worktrees/veyon/translations/Transifex/2026-12-11/azahar')
rows=json.loads((D/'review-proposal.json').read_text(encoding='utf-8'));XML='{http://www.w3.org/XML/1998/namespace}lang'
def new_tu(x,verified=True):
 tu=ET.Element('tu',{'tuid':x['translation_id']})
 for name,value in [('project','Azahar Emulator'),('resource',x['resource']),('key',x.get('key') or '')]:ET.SubElement(tu,'prop',{'type':name}).text=value
 if verified:
  ET.SubElement(tu,'prop',{'type':'verification-status'}).text='reviewed-and-read-back';ET.SubElement(tu,'prop',{'type':'verified-date'}).text='2026-12-11'
 for lang,value in [('en',x['source']),('sv',x['target'])]:ET.SubElement(ET.SubElement(tu,'tuv',{XML:lang}),'seg').text=value
 return tu
p=Path('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210/sv-transifex-reviewed.tmx');tree=ET.parse(p);body=tree.getroot().find('body');byid={tu.get('tuid'):tu for tu in body.findall('tu')};changed=added=0
for x in rows:
 tu=byid.get(x['translation_id'])
 if tu is None:tu=new_tu(x);body.append(tu);added+=1
 else:
  for lang,value in [('en',x['source']),('sv',x['target'])]:
   tuv=next((v for v in tu.findall('tuv') if v.get(XML,'').startswith(lang)),None)
   if tuv is None:tuv=ET.SubElement(tu,'tuv',{XML:lang})
   seg=tuv.find('seg')
   if seg is None:seg=ET.SubElement(tuv,'seg')
   seg.text=value
  for name,value in [('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:
   prop=next((z for z in tu.findall('prop') if z.get('type')==name),None)
   if prop is None:prop=ET.SubElement(tu,'prop',{'type':name})
   prop.text=value
  changed+=1
tree.write(p,encoding='utf-8',xml_declaration=True)
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});b=ET.SubElement(root,'body')
for x in rows:b.append(new_tu(x))
ET.ElementTree(root).write('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210/sv-transifex-azahar-20261211.tmx',encoding='utf-8',xml_declaration=True)
print(json.dumps({'global_tm_updated':changed,'global_tm_added':added,'dedicated_entries':len(rows)},indent=2))
