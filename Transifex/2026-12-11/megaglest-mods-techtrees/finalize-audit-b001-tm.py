import json,pathlib,xml.etree.ElementTree as ET,re
D=pathlib.Path(__file__).parent;TM=pathlib.Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208');rows=json.load(open(D/'audit-b001-review.json'));read=json.load(open(D/'audit-b001-api-readback.json'));assert len(rows)==len(read)==40 and all(x['match'] for x in read)
ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace')
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});body=ET.SubElement(root,'body')
for r in rows:
 tu=ET.SubElement(body,'tu',{'tuid':r['translation_id']})
 for name,value in [('project','MegaGlest Mods: Techtrees'),('resource',r['resource']),('key',r['key']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:ET.SubElement(tu,'prop',{'type':name}).text=value
 if r.get('comment'):ET.SubElement(tu,'prop',{'type':'review-comment'}).text=r['comment']
 if r['reviewed_target']!=r['original_target']:ET.SubElement(tu,'prop',{'type':'previous-target'}).text=r['original_target']
 for lang,val in [('en',r['source_forms'].get('other','')),('sv',r['reviewed_target'])]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=val
ET.indent(root,space='  ');stand=TM/'sv-transifex-meglest-techtrees-review-audit-b001-20261211.tmx';ET.ElementTree(root).write(stand,encoding='utf-8',xml_declaration=True);ET.parse(stand)
master=TM/'sv-transifex-reviewed.tmx';raw=master.read_text(encoding='utf-8');new=[]
for r in rows:
 tid=r['translation_id'];pat=re.compile(r'    <tu tuid="'+re.escape(tid)+r'">.*?    </tu>\n',re.S);m=pat.search(raw)
 if m:
  # Replace an existing TU block to ensure a reviewed correction overwrites any former TM target.
  raw=raw[:m.start()]+raw[m.end():]
 tu=ET.Element('tu',{'tuid':tid})
 for name,value in [('project','MegaGlest Mods: Techtrees'),('resource',r['resource']),('key',r['key']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:ET.SubElement(tu,'prop',{'type':name}).text=value
 if r.get('comment'):ET.SubElement(tu,'prop',{'type':'review-comment'}).text=r['comment']
 if r['reviewed_target']!=r['original_target']:ET.SubElement(tu,'prop',{'type':'previous-target'}).text=r['original_target']
 for lang,val in [('en',r['source_forms'].get('other','')),('sv',r['reviewed_target'])]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=val
 new.append(ET.tostring(tu,encoding='unicode'))
insert=''.join('    '+line+'\n' for chunk in new for line in chunk.splitlines());needle='  </body>';assert raw.count(needle)==1;raw=raw.replace(needle,insert+needle);master.write_text(raw,encoding='utf-8');ET.parse(master)
ids=[tu.get('tuid') for tu in ET.parse(master).findall('.//tu')];assert len(ids)==len(set(ids));assert all(t in ids for t in (r['translation_id'] for r in rows))
print(json.dumps({'standalone_units':len(ET.parse(stand).findall('.//tu')),'master_unique_ids':len(ids),'batch_verified':40},ensure_ascii=False))
