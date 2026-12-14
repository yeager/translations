import json,pathlib,shutil,xml.etree.ElementTree as ET
D=pathlib.Path(__file__).parent
review=json.loads((D/'memegen-reviewed.json').read_text())
root=ET.Element('tmx',{'version':'1.4'});header=ET.SubElement(root,'header',{'creationtool':'Nextcloud Transifex Swedish review','creationtoolversion':'2026-12-14','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=ET.SubElement(root,'body');xml='{http://www.w3.org/XML/1998/namespace}'
for r in review['rows']:
 for form,source in r['source'].items():
  target=r['target_after'][form];tuid=f"o:nextcloud:p:nextcloud:r:memegen:s:{r['source_id']}:l:sv:{form}"
  tu=ET.SubElement(body,'tu',{'tuid':tuid})
  for typ,value in [('x-project','Nextcloud'),('x-resource','memegen'),('x-review-date','2026-12-14'),('x-reviewed','true'),('x-key',str(r.get('key') or '')),('x-context',str(r.get('context') or '')),('x-occurrences',str(r.get('occurrences') or ''))]:ET.SubElement(tu,'prop',{'type':typ}).text=value
  for lang,text in [('en',source),('sv',target)]:
   tuv=ET.SubElement(tu,'tuv',{xml+'lang':lang});ET.SubElement(tuv,'seg').text=text
ET.indent(root,space='  ');out=D/'memegen-reviewed.tmx';ET.ElementTree(root).write(out,encoding='utf-8',xml_declaration=True)
# Structural checks on output and exact source/target pair inventory.
check=ET.parse(out).getroot();units=check.find('body').findall('tu');expected={(r['source'][f],r['target_after'][f]) for r in review['rows'] for f in r['source']};actual=set()
for tu in units:
 seg={v.get(xml+'lang'):v.find('seg').text or '' for v in tu.findall('tuv')}
 if set(seg)!={'en','sv'}:raise RuntimeError('TMX language pair mismatch')
 actual.add((seg['en'],seg['sv']))
if len(units)!=review['row_count'] or actual!=expected:raise RuntimeError('TMX does not exactly match reviewed rows')
print({'tmx_units':len(units),'path':str(out)})
