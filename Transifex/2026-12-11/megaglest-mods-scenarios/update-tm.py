import json
from pathlib import Path
from xml.etree import ElementTree as ET
D=Path(__file__).parent
TM=Path('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210/sv-transifex-reviewed.tmx')
rows=json.loads((D/'live-rows.json').read_text())
root=ET.parse(TM).getroot();body=root.find('body')
existing={tu.get('tuid'):tu for tu in body.findall('tu')}
if len(existing)!=len(body.findall('tu')):raise SystemExit('Existing TMX has duplicate IDs')
ns='{http://www.w3.org/XML/1998/namespace}'
def child(parent,tag,**attrs):
 return parent.find(tag)
def set_text(parent,tag,value,attrs=None):
 elem=parent.find(tag)
 if elem is None:elem=ET.SubElement(parent,tag,attrs or {})
 elif attrs:
  for k,v in attrs.items():elem.set(k,v)
 elem.text=value
added=updated=0
for row in rows:
 tid=row['translation_id']; tu=existing.get(tid)
 if tu is None:
  tu=ET.SubElement(body,'tu',{'tuid':tid});added+=1
 else:updated+=1
 props={p.get('type'):p for p in tu.findall('prop')}
 values={'project':'MegaGlest mods: scenarios','resource':row['resource_id'],'verification-status':'reviewed-and-read-back','verified-date':'2026-12-11'}
 if row.get('key'):values['key']=row['key']
 for name,value in values.items():
  p=props.get(name)
  if p is None:p=ET.SubElement(tu,'prop',{'type':name})
  p.text=value
 tuv_by_lang={t.get(ns+'lang'):t for t in tu.findall('tuv')}
 for lang,text in [('en',row['source_forms'].get('other') or next(iter(row['source_forms'].values()))),('sv',row['target_forms'].get('other') or next(iter(row['target_forms'].values())))]:
  tuv=tuv_by_lang.get(lang)
  if tuv is None:tuv=ET.SubElement(tu,'tuv',{ns+'lang':lang})
  seg=tuv.find('seg')
  if seg is None:seg=ET.SubElement(tuv,'seg')
  seg.text=text
ET.indent(root,space='  ')
ET.ElementTree(root).write(TM,encoding='utf-8',xml_declaration=True)
print(json.dumps({'updated_existing':updated,'added':added,'total_rows':len(rows),'tmx_path':str(TM)}))
