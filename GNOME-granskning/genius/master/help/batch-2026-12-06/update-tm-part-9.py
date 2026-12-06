from pathlib import Path
import hashlib,html,json,re
b=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help/batch-2026-12-06'); tm=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
rows=json.loads((b/'row-review-part-9.json').read_text()); semantic=[r for r in rows if not r['nontranslatable_code_example']]; updates={r['msgid']:r['proposed'] for r in semantic if r['changed']}
raw=tm.read_bytes(); pat=re.compile(rb'<tu>(.*?)</tu>',re.S); en=re.compile(rb'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',re.S); sv=re.compile(rb'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',re.S); prop=b'<prop type="project">gnome:reviewed/genius/master/help</prop>'; counts={s:0 for s in updates}
def repl(m):
 block=m.group(0)
 if prop not in block:return block
 em=en.search(block)
 if not em:return block
 source=html.unescape(em.group(1).decode())
 if source not in updates:return block
 sm=sv.search(block)
 if not sm:raise RuntimeError('missing sv target '+source[:50])
 counts[source]+=1
 return block[:sm.start(1)]+html.escape(updates[source],quote=False).encode()+block[sm.end(1):]
updated,n=pat.subn(repl,raw)
if any(v!=1 for v in counts.values()):raise RuntimeError('pair count mismatch '+repr({k:v for k,v in counts.items() if v!=1}))
tm.write_bytes(updated)
report={'component':'genius/master/help','review_batch':9,'reviewed_semantic_pairs':len(semantic),'changed_pairs':len(updates),'unchanged_semantic_pairs':len(semantic)-len(updates),'tm_project_pairs_updated':len(updates),'new_pairs_added':0,'missing_pairs':0,'wrong_pairs':0,'code_examples_excluded':sum(r['nontranslatable_code_example'] for r in rows),'project':'gnome:reviewed/genius/master/help','tmx_sha256':hashlib.sha256(updated).hexdigest(),'tmx_bytes':len(updated),'tmx_units':n,'tmx_unique_en_sv_pairs':None,'updated_pair_count_by_source':counts}
(b/'tm-update-part-9.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='updated_pair_count_by_source'},ensure_ascii=False,indent=2))
