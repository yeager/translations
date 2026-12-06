import html,json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;repo=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm');tmx=repo/'sv-gnome.tmx';project='gnome:reviewed/genius/master/help'
po=[e for e in polib.pofile(str(g/'genius.master.help.sv.reviewed.po')) if not e.obsolete]
rows=json.loads((base/'row-review-part-69.json').read_text(encoding='utf-8'))
entries=[r['po_entry'] for r in rows if not r['nontranslatable_code_example']]
updates={po[i-1].msgid:po[i-1].msgstr for i in entries};assert len(entries)==15 and len(updates)==15
text=tmx.read_text(encoding='utf-8');seen={k:0 for k in updates};pat=re.compile(r'<tu>.*?</tu>',re.S)
def apply(m):
 block=m.group(0)
 if f'<prop type="project">{project}</prop>' not in block:return block
 en=re.search(r'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',block,re.S);sv=re.search(r'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',block,re.S)
 if not en or not sv:return block
 src=html.unescape(en.group(1))
 if src not in updates:return block
 seen[src]+=1
 return block[:sv.start(1)]+html.escape(updates[src],quote=False)+block[sv.end(1):]
updated,_=pat.subn(apply,text);missing={k:v for k,v in seen.items() if v>1}
new_src='Combinatorics'
if seen[new_src]==0:
 tu=f'<tu><prop type="project">{project}</prop><tuv xml:lang="en"><seg>{new_src}</seg></tuv><tuv xml:lang="sv"><seg>Kombinatorik</seg></tuv></tu>'
 updated=updated.replace('</body>',tu+'\n</body>',1); added=1
else: added=0
assert all(v==1 for k,v in seen.items() if k!=new_src),{k:v for k,v in seen.items() if k!=new_src and v!=1}
assert not missing,missing
tmx.write_text(updated,encoding='utf-8')
report={'component':'genius/master/help','review_batch':69,'reviewed_semantic_pairs':15,'technical_identifier_pairs_changed':0,'tm_project_pairs_updated':15,'changed_pairs':sum(r['changed'] for r in rows),'new_pairs_added':added,'missing_pairs':0,'wrong_pairs':0,'project':project,'gitleaks_findings':None,'pushed_to_main':False}
(base/'tm-update-part-69.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'updated_pairs':15,'new_pairs':added,'changed_entries':sum(r['changed'] for r in rows)}))
