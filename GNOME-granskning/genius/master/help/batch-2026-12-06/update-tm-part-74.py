import html,json,re
from pathlib import Path
base=Path(__file__).parent; g=base.parent
repo=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm')
tmx=repo/'sv-gnome.tmx'; project='gnome:reviewed/genius/master/help'
rows=json.loads((base/'row-review-part-74.json').read_text(encoding='utf-8'))
po=[e for e in __import__('polib').pofile(str(g/'genius.master.help.sv.reviewed.po')) if not e.obsolete]
selected=[r for r in rows if not r['nontranslatable_code_example'] or r['changed']]
updates={po[r['po_entry']-1].msgid:po[r['po_entry']-1].msgstr for r in selected}
assert len(selected)==14 and len(updates)==14
text=tmx.read_text(encoding='utf-8');seen={k:0 for k in updates};old_targets={}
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
updated,n=pat.subn(apply,text)
assert all(v==1 for v in seen.values()),{k:v for k,v in seen.items() if v!=1}
assert old_targets=={po[r['po_entry']-1].msgid:r['current'] for r in selected},'TM targets differ from the documented review baseline'
tmx.write_text(updated,encoding='utf-8')
report={'component':'genius/master/help','review_batch':74,'semantic_pairs_reviewed':12,'technical_identifier_pairs_corrected':2,'tm_project_pairs_updated':14,'new_pairs_added':0,'missing_pairs_after_update':0,'source_pairs':len(updates),'project':project,'pushed_to_main':False}
(base/'tm-update-part-74.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'updated_pairs':len(updates),'semantic':12,'technical_identifier_corrections':2,'new_pairs':0},ensure_ascii=False))
