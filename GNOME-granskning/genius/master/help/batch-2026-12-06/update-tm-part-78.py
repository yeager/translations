import html,json,re
from pathlib import Path
base=Path(__file__).parent;rows=json.loads((base/'row-review-part-78.json').read_text(encoding='utf-8'));project='gnome:reviewed/genius/master/help';tmx=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx');text=tmx.read_text(encoding='utf-8')
semantic=[r for r in rows if not r['nontranslatable_code_example']];targets={r['msgid']:r['proposed'] for r in semantic};assert len(targets)==10;units={};pat=re.compile(r'<tu>.*?</tu>',re.S)
def patch(m):
 block=m.group(0)
 if f'<prop type="project">{project}</prop>' not in block:return block
 en=re.search(r'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',block,re.S);sv=re.search(r'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',block,re.S)
 if not en or not sv:return block
 src=html.unescape(en.group(1))
 if src not in targets:return block
 assert src not in units,src;units[src]=html.unescape(sv.group(1));return block[:sv.start(1)]+html.escape(targets[src],quote=False)+block[sv.end(1):]
new,_=pat.subn(patch,text)
missing=set(targets)-set(units)
for src in sorted(missing):
 block='\n    <tu>\n      <prop type=\"project\">'+project+'</prop>\n      <tuv xml:lang=\"en\"><seg>'+html.escape(src,quote=False)+'</seg></tuv>\n      <tuv xml:lang=\"sv\"><seg>'+html.escape(targets[src],quote=False)+'</seg></tuv>\n    </tu>\n'
 new=new.replace('</body>',block+'</body>',1);units[src]=None
assert set(units)==set(targets);tmx.write_text(new,encoding='utf-8')
import xml.etree.ElementTree as ET
root=ET.parse(tmx).getroot();verified={}
for tu in root.iter('tu'):
 props={x.get('type'):''.join(x.itertext()) for x in tu.findall('prop')}
 if props.get('project')!=project:continue
 vals={x.get('{http://www.w3.org/XML/1998/namespace}lang'):''.join(x.itertext()) for x in tu.findall('tuv')}
 if vals.get('en') in targets:assert vals['en'] not in verified;verified[vals['en']]=vals.get('sv')
assert verified==targets
report={'component':'genius/master/help','review_batch':78,'semantic_pairs_reviewed':len(semantic),'semantic_pairs_verified':len(verified),'tm_project_pairs_updated':sum(units[k] is not None and units[k]!=targets[k] for k in targets),'unchanged_pairs':sum(units[k]==targets[k] for k in targets),'new_pairs_added':len(missing),'missing_pairs_after_update':0,'project':project}
(base/'tm-update-part-78.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n');print(json.dumps(report,ensure_ascii=False))
