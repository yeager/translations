import html,json,re
from pathlib import Path
base=Path(__file__).parent
rows=json.loads((base/'row-review-part-76.json').read_text(encoding='utf-8'))
project='gnome:reviewed/genius/master/help'
tmx=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
text=tmx.read_text(encoding='utf-8')
units={}
pat=re.compile(r'<tu>.*?</tu>',re.S)
def patch(m):
 block=m.group(0)
 if f'<prop type="project">{project}</prop>' not in block:return block
 en=re.search(r'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',block,re.S)
 sv=re.search(r'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',block,re.S)
 if not en or not sv:return block
 src=html.unescape(en.group(1))
 if src in targets:
  assert src not in units,src
  units[src]=html.unescape(sv.group(1))
  val=html.escape(targets[src],quote=False)
  return block[:sv.start(1)]+val+block[sv.end(1):]
 return block
semantic=[r for r in rows if not r['nontranslatable_code_example']]
targets={r['msgid']:r['proposed'] for r in semantic}
assert len(targets)==11
new,_=pat.subn(patch,text)
assert set(units)==set(targets),(set(targets)-set(units),set(units)-set(targets))
tmx.write_text(new,encoding='utf-8')
# Parse the complete TMX, then independently verify every reviewed source/target pair in its Genius project.
import xml.etree.ElementTree as ET
root=ET.parse(tmx).getroot()
verified={}
for tu in root.iter('tu'):
 props={x.get('type'):''.join(x.itertext()) for x in tu.findall('prop')}
 if props.get('project')!=project:continue
 vals={x.get('{http://www.w3.org/XML/1998/namespace}lang'):''.join(x.itertext()) for x in tu.findall('tuv')}
 if vals.get('en') in targets:
  assert vals['en'] not in verified,vals['en']
  verified[vals['en']]=vals.get('sv')
assert verified==targets
report={'component':'genius/master/help','review_batch':76,'semantic_pairs_reviewed':11,'semantic_pairs_verified':len(verified),'tm_project_pairs_updated':sum(units[k]!=targets[k] for k in targets),'unchanged_pairs':sum(units[k]==targets[k] for k in targets),'new_pairs_added':0,'missing_pairs_after_update':0,'project':project}
(base/'tm-update-part-76.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(report,ensure_ascii=False))
