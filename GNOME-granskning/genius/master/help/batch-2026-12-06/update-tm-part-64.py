import html,json,re
from pathlib import Path
base=Path(__file__).parent
repo=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm')
tmx=repo/'sv-gnome.tmx'
project='gnome:reviewed/genius/master/help'
rows=[r for r in json.loads((base/'row-review-part-64.json').read_text(encoding='utf-8')) if not r['nontranslatable_code_example']]
updates={r['msgid']:r['proposed'] for r in rows}
text=tmx.read_text(encoding='utf-8')
seen={k:0 for k in updates}
pat=re.compile(r'<tu>.*?</tu>',re.S)
def apply(m):
 block=m.group(0)
 if f'<prop type="project">{project}</prop>' not in block:return block
 en=re.search(r'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',block,re.S)
 sv=re.search(r'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',block,re.S)
 if not en or not sv:return block
 source=html.unescape(en.group(1))
 if source not in updates:return block
 seen[source]+=1
 target=html.escape(updates[source],quote=False)
 return block[:sv.start(1)]+target+block[sv.end(1):]
updated,n=pat.subn(apply,text)
assert n>0
missing={k:v for k,v in seen.items() if not v}
assert not missing,missing
assert all(v==1 for v in seen.values()),seen
tmx.write_text(updated,encoding='utf-8')
report={'component':'genius/master/help','review_batch':64,'reviewed_semantic_pairs':len(rows),'changed_pairs':sum(r['changed'] for r in rows),'unchanged_semantic_pairs':sum(not r['changed'] for r in rows),'technical_rows_excluded':12,'tm_project_pairs_updated':sum(seen.values()),'new_pairs_added':0,'missing_pairs':0,'wrong_pairs':0,'project':project,'gitleaks_findings':None,'pushed_to_main':False}
(base/'tm-update-part-64.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'updated_pairs':sum(seen.values()),'changed_pairs':report['changed_pairs']}))
