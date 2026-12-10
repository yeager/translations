import html,json,re,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'review-proposal.json').read_text(encoding='utf-8'))
XML='{http://www.w3.org/XML/1998/namespace}lang'
def prop(tu,name):return next((p.text or '' for p in tu.findall('prop') if p.get('type')==name),'')
def segment(tu,lang):
 for tuv in tu.findall('tuv'):
  if tuv.get(XML,'').lower().startswith(lang):
   seg=tuv.find('seg')
   if seg is not None:return ''.join(seg.itertext())
 return None
def set_segment(tu,lang,value):
 tuv=next((x for x in tu.findall('tuv') if x.get(XML,'').lower().startswith(lang)),None)
 if tuv is None:tuv=ET.SubElement(tu,'tuv',{XML:lang})
 seg=tuv.find('seg')
 if seg is None:seg=ET.SubElement(tuv,'seg')
 seg.text=value
def put_prop(tu,name,value):
 p=next((p for p in tu.findall('prop') if p.get('type')==name),None)
 if p is None:p=ET.SubElement(tu,'prop',{'type':name})
 p.text=value
def new_tu(x,project,resource,verify=False):
 tu=ET.Element('tu',{'tuid':x['translation_id']})
 ET.SubElement(tu,'prop',{'type':'project'}).text=project
 ET.SubElement(tu,'prop',{'type':'resource'}).text=resource
 ET.SubElement(tu,'prop',{'type':'key'}).text=x.get('key') or ''
 if verify:
  ET.SubElement(tu,'prop',{'type':'verification-status'}).text='reviewed-and-read-back'
  ET.SubElement(tu,'prop',{'type':'verified-date'}).text='2026-12-11'
 set_segment(tu,'en',x['source']);set_segment(tu,'sv',x['target'])
 return tu
# Update the QGIS-wide TMX without reserializing the large legacy file. It has
# mixed CRLF content inside source segments, so patch only matching TU blocks.
p=Path('sv-qgis.tmx');data=subprocess.check_output(['git','show','25b19635:sv-qgis.tmx']);tu_re=re.compile(rb'<tu(?:\s[^>]*)?>.*?</tu>',re.S);sv_tuv_re=re.compile(rb'(<tuv\s+xml:lang="sv"\s*>.*?<seg>)(.*?)(</seg>.*?</tuv>)',re.S)
changed_sources=set();added_sources=set();matches=[]
for m in tu_re.finditer(data):
 try:tu=ET.fromstring(m.group(0))
 except ET.ParseError:continue
 if 'qgis' not in prop(tu,'project').lower():continue
 src=segment(tu,'en')
 x=next((x for x in rows if x['source']==src),None)
 if x is None:continue
 block=m.group(0);sm=sv_tuv_re.search(block)
 if sm is None:continue
 new_tuv=sm.group(1)+html.escape(x['target'],quote=False).encode('utf-8')+sm.group(3)
 replacement=block[:sm.start()]+new_tuv+block[sm.end():]
 matches.append((m.start(),m.end(),tu.get('tuid'),src,replacement))
 changed_sources.add(src)
# Apply source-preserving byte-range edits from end to start.
for start,end,tuid,src,replacement in reversed(matches):data=data[:start]+replacement+data[end:]
missing=[]
for x in rows:
 if x['source'] not in changed_sources and x['source'] not in added_sources:
  missing.append(x);added_sources.add(x['source'])
body_end=data.rfind(b'</body>')
if body_end<0:raise ValueError('Missing TMX body end')
new=[]
for x in missing:
 t=new_tu(x,'yeager:qgis','release-4.4-qgis-application')
 new.append(ET.tostring(t,encoding='utf-8'))
if new:data=data[:body_end]+b'\n'.join(new)+b'\n  '+data[body_end:]
p.write_bytes(data)
# Update the global Transifex-reviewed corpus and append uniquely keyed entries.
p=Path('sv-transifex-reviewed.tmx');tree=ET.parse(p);body=tree.getroot().find('body');by_id={tu.get('tuid'):tu for tu in body.findall('tu')};changed=0;added=0
for x in rows:
 tu=by_id.get(x['translation_id'])
 if tu is None:
  tu=new_tu(x,'QGIS Desktop','QGIS 4.4 application',True);body.append(tu);by_id[x['translation_id']]=tu;added+=1
 else:
  set_segment(tu,'en',x['source']);set_segment(tu,'sv',x['target']);put_prop(tu,'verification-status','reviewed-and-read-back');put_prop(tu,'verified-date','2026-12-11');changed+=1
tree.write(p,encoding='utf-8',xml_declaration=True)
# Dedicated TMX file for this Transifex resource, stored at the TMX root.
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});b=ET.SubElement(root,'body')
for x in rows:b.append(new_tu(x,'QGIS Desktop','QGIS 4.4 application',True))
ET.ElementTree(root).write('sv-transifex-qgis-desktop-4.4-20261211.tmx',encoding='utf-8',xml_declaration=True)
print(json.dumps({'qgis_existing_tu_matches_updated':len(matches),'qgis_new_unique_sources':len(missing),'global_existing_updated':changed,'global_new':added,'dedicated':len(rows)},indent=2))
