import json,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent;rows=json.loads((D/'planetary-features-batch-064-candidates.json').read_text());reads={x['translation_id']:x for x in json.loads((D/'planetary-features-batch-064-api-readback.json').read_text())};tm=Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208')
for name in ['sv-transifex-stellarium-20261212.tmx','sv-transifex-reviewed.tmx']:
 p=tm/name;tree=ET.parse(p);body=tree.getroot().find('body');existing={x.get('tuid'):x for x in body.findall('tu')}
 for x in rows:
  a=reads[x['id']];assert a['exact'] and a['reviewed']
  tu=existing.get(x['id'])
  if tu is None:tu=ET.SubElement(body,'tu',{'tuid':x['id']})
  for child in list(tu):tu.remove(child)
  for typ,val in [('project','Stellarium'),('resource','planetary-features (master)'),('key',x['source']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-12')]:ET.SubElement(tu,'prop',{'type':typ}).text=val
  for lang,text in [('en',x['source']),('sv',a['target_forms'].get('other',''))]:
   tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
 ET.indent(tree,space='  ');tree.write(p,encoding='utf-8',xml_declaration=True)
# self-contained batch TMX audit copy
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager/swedish-tm','creationtoolversion':'1.0','segtype':'sentence','adminlang':'en','srclang':'en','datatype':'PlainText'});body=ET.SubElement(root,'body')
for x in rows:
 a=reads[x['id']];tu=ET.SubElement(body,'tu',{'tuid':x['id']})
 for typ,val in [('project','Stellarium'),('resource','planetary-features (master)'),('key',x['source']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-12')]:ET.SubElement(tu,'prop',{'type':typ}).text=val
 for lang,text in [('en',x['source']),('sv',a['target_forms'].get('other',''))]:tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
ET.indent(root,space='  ');ET.ElementTree(root).write(tm/'sv-transifex-stellarium-20261212-batch-064.tmx',encoding='utf-8',xml_declaration=True)
print('Updated shared and Stellarium TMX; batch TMX has',len(rows),'units')
