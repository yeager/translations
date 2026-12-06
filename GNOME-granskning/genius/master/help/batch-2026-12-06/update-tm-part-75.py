import html,json,re
from pathlib import Path
import polib
base=Path(__file__).parent; archive=base.parent
repo=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm')
tmx=repo/'sv-gnome.tmx'; project='gnome:reviewed/genius/master/help'
rows=json.loads((base/'review-changes-part-75.json').read_text(encoding='utf-8'))
po=[e for e in polib.pofile(str(archive/'genius.master.help.sv.reviewed.po')) if not e.obsolete]
updates={po[r['po_entry']-1].msgid:po[r['po_entry']-1].msgstr for r in rows}
assert len(rows)==len(updates)==9
text=tmx.read_text(encoding='utf-8'); seen={k:0 for k in updates};old_targets={}
pat=re.compile(r'<tu>.*?</tu>',re.S)
def apply(m):
 block=m.group(0)
 if f'<prop type="project">{project}</prop>' not in block:return block
 en=re.search(r'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',block,re.S)
 sv=re.search(r'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',block,re.S)
 if not en or not sv:return block
 src=html.unescape(en.group(1))
 if src not in updates:return block
 seen[src]+=1;old_targets[src]=html.unescape(sv.group(1))
 return block[:sv.start(1)]+html.escape(updates[src],quote=False)+block[sv.end(1):]
updated,_=pat.subn(apply,text)
assert all(v==1 for v in seen.values()),{k:v for k,v in seen.items() if v!=1}
assert old_targets=={po[r['po_entry']-1].msgid:r['current'] for r in rows},'TM targets differ from the documented review baseline'
tmx.write_text(updated,encoding='utf-8')
report={'component':'genius/master/help','review_batch':75,'semantic_pairs_reviewed':5,'technical_identifier_pairs_corrected':4,'tm_project_pairs_updated':9,'new_pairs_added':0,'missing_pairs_after_update':0,'source_pairs':len(updates),'project':project,'pushed_to_main':False}
(base/'tm-update-part-75.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'updated_pairs':len(updates),'semantic':5,'technical_identifiers':4,'new_pairs':0},ensure_ascii=False))
