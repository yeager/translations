import html,json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent
repo=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm');tmx=repo/'sv-gnome.tmx';project='gnome:reviewed/genius/master/help'
po=[e for e in polib.pofile(str(g/'genius.master.help.sv.reviewed.po')) if not e.obsolete]
rows=json.loads((base/'row-review-part-65.json').read_text(encoding='utf-8'))
entries=[r['po_entry'] for r in rows if not r['nontranslatable_code_example']]
entries += [r['po_entry'] for r in rows if r['nontranslatable_code_example'] and r['changed']]
fix=json.loads((base/'terminology-correction-kolonnrum.json').read_text(encoding='utf-8'))
entries += [r['po_entry'] for r in fix['corrected_occurrences'] if r['po_entry'] not in entries]
assert len(entries)==17 and len(set(entries))==17,entries
updates={po[i-1].msgid:po[i-1].msgstr for i in entries};assert len(updates)==17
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
updated,n=pat.subn(apply,text);assert all(v==1 for v in seen.values()),{k:v for k,v in seen.items() if v!=1}
tmx.write_text(updated,encoding='utf-8')
report={'component':'genius/master/help','review_batch':65,'reviewed_semantic_pairs':12,'technical_identifier_pair_corrected':1,'historical_term_pairs_corrected':4,'tm_project_pairs_updated':17,'changed_pairs':sum(r['changed'] for r in rows)+4,'new_pairs_added':0,'missing_pairs':0,'wrong_pairs':0,'project':project,'gitleaks_findings':None,'pushed_to_main':False}
(base/'tm-update-part-65.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'updated_pairs':len(updates),'missing':0,'current batch changed':sum(r['changed'] for r in rows)}))
