import json,re
from pathlib import Path
from xml.etree import ElementTree as ET
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text())
receipt=json.loads((D/'apply-ultrapack-receipt.json').read_text())
extra=json.loads((D/'extra-review-receipt.json').read_text())
rowmap={r['translation_id']:r for r in rows}
items={x['translation_id']:x for x in receipt}
for x in extra:
 r=next(r for r in rows if r['translation_id']==x['translation_id'])
 items[x['translation_id']]={'translation_id':x['translation_id'],'resource_id':r['resource_id'],'resource':r['resource'],'key':r['key'],'source':'africans','target':x['target'],'reviewed':r['reviewed']}
assert len(items)==581,(len(items)) # Exact-key matches across 15 resource files
ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace')
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});body=ET.SubElement(root,'body')
for x in items.values():
 r=rowmap[x['translation_id']];tu=ET.SubElement(body,'tu',{'tuid':x['translation_id']})
 for name,value in [('project','MegaGlest Mods: Techtrees'),('resource',r['resource']),('key',r['key']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:ET.SubElement(tu,'prop',{'type':name}).text=value
 if r.get('context'):ET.SubElement(tu,'prop',{'type':'context'}).text=r['context']
 for lang,text in [('en',x['source']),('sv',x['target'])]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
ET.indent(root,space='  ')
standalone=D/'sv-transifex-meglest-techtrees-ultrapack-20261211.tmx';standalone.write_bytes(b"<?xml version='1.0' encoding='utf-8'?>\n"+ET.tostring(root,encoding='utf-8')+b'\n')
tm=Path('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210/sv-transifex-reviewed.tmx');raw=tm.read_text(encoding='utf-8')
for tid in items:
 if f'tuid="{tid}"' in raw:raise RuntimeError('Duplicate TMX id: '+tid)
fragments=[ET.tostring(t,encoding='unicode') for t in list(body)]
insert='\n'.join('    '+line for chunk in fragments for line in chunk.splitlines())+'\n';needle='  </body>'
if raw.count(needle)!=1:raise RuntimeError('Unexpected TMX terminator')
tm.write_text(raw.replace(needle,insert+needle),encoding='utf-8')
for p in (standalone,tm):
 tree=ET.parse(p);ids=[e.get('tuid') for e in tree.findall('.//tu')]
 if len(ids)!=len(set(ids)):raise RuntimeError(f'Duplicate IDs in {p}')
 if p==standalone and len(ids)!=len(items):raise RuntimeError('Standalone count mismatch')
print(json.dumps({'standalone_units':len(items),'newly_translated':len(receipt),'second_pass_corrections':len(extra),'standalone_xml_valid':True,'global_xml_valid':True},ensure_ascii=False))
