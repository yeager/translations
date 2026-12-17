import json,xml.etree.ElementTree as ET
from pathlib import Path
TM=Path('/home/yeager/.codex/worktrees/0ad-review/swedish-tm/sv-transifex-veyon.tmx');P=Path(__file__).parent;rows=json.loads((P/'reviewed-rows-128.json').read_text());ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace');tree=ET.parse(TM);root=tree.getroot();body=root.find('.//body');by={x.get('tuid'):x for x in root.findall('.//tu')};ns={'xml':'http://www.w3.org/XML/1998/namespace'}
for x in rows:
 uid=x['resource_string_id']+':l:sv';tu=by.get(uid)
 if tu is None:
  tu=ET.SubElement(body,'tu',{'tuid':uid});by[uid]=tu
 for typ,val in [('project','Transifex:Veyon'),('resource',x['resource'].rsplit(':',1)[-1]),('source-string-id',x['resource_string_id']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-17')]:
  prop=next((p for p in tu.findall('prop') if p.get('type')==typ),None)
  if prop is None:prop=ET.SubElement(tu,'prop',{'type':typ})
  prop.text=val
 se=tu.find("tuv[@xml:lang='en']/seg",ns);te=tu.find("tuv[@xml:lang='sv']/seg",ns)
 if se is None:se=ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'}),'seg')
 if te is None:te=ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'}),'seg')
 se.text=x['source'].get('other','');te.text=x['reviewed_target'].get('other','')
tree.write(TM,encoding='utf-8',xml_declaration=True);print('TMX updated',len(rows),'unique ids',len({x['resource_string_id'] for x in rows}))
