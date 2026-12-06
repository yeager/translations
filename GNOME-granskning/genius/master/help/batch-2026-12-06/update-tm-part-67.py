import html,json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;repo=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm');tmx=repo/'sv-gnome.tmx';project='gnome:reviewed/genius/master/help'
po=[e for e in polib.pofile(str(g/'genius.master.help.sv.reviewed.po')) if not e.obsolete]
rows=json.loads((base/'row-review-part-67.json').read_text(encoding='utf-8'))
entries=[r['po_entry'] for r in rows if not r['nontranslatable_code_example']]
entries += [r['po_entry'] for r in rows if r['nontranslatable_code_example'] and r['changed']]
assert len(entries)==13 and len(set(entries))==13
updates={po[i-1].msgid:po[i-1].msgstr for i in entries};assert len(updates)==13
text=tmx.read_text(encoding='utf-8');seen={k:0 for k in updates};pat=re.compile(r'<tu>.*?</tu>',re.S)
def apply(m):
 block=m.group(0)
 if f'<prop type="project">{project}</prop>' not in block:return block
 en=re.search(r'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',block,re.S)
 sv=re.search(r'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',block,re.S)
 if not en or not sv:return block
 src=html.unescape(en.group(1))
 if src not in updates:return block
 seen[src]+=1
 return block[:sv.start(1)]+html.escape(updates[src],quote=False)+block[sv.end(1):]
updated,_=pat.subn(apply,text);assert all(v==1 for v in seen.values()),{k:v for k,v in seen.items() if v!=1}
tmx.write_text(updated,encoding='utf-8')
report={'component':'genius/master/help','review_batch':67,'reviewed_semantic_pairs':11,'corrected_translatable_signature_pairs':1,'corrected_source_identifier_pair':1,'tm_project_pairs_updated':13,'changed_pairs':sum(r['changed'] for r in rows),'new_pairs_added':0,'missing_pairs':0,'wrong_pairs':0,'project':project,'gitleaks_findings':None,'pushed_to_main':False}
(base/'tm-update-part-67.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'updated_pairs':len(updates),'missing':0,'changed_entries':sum(r['changed'] for r in rows)}))
