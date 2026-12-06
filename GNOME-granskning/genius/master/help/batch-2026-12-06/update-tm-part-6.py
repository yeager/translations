from __future__ import annotations
import hashlib, html, json, re
from pathlib import Path
import polib
arc=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205');tmrepo=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm');base=arc/'GNOME-granskning/genius/master/help';batch=base/'batch-2026-12-06';tmx=tmrepo/'sv-gnome.tmx'
po=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'));active=[e for e in po if not e.obsolete and e.msgid];rows=json.loads((batch/'row-review-part-6.json').read_text());codes={126,127,129,131,138,139,140,148,149};semantic=[r for r in rows if r['po_entry'] not in codes];updates={active[r['po_entry']-1].msgid:active[r['po_entry']-1].msgstr for r in semantic if r['changed']}
assert len(semantic)==16 and len(updates)==10 and sum(not r['changed'] for r in semantic)==6
raw=tmx.read_bytes();counts={s:0 for s in updates};pat=re.compile(rb'<tu>(.*?)</tu>',re.S);en_re=re.compile(rb'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',re.S);sv_re=re.compile(rb'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',re.S);prop=b'<prop type="project">gnome:reviewed/genius/master/help</prop>'
def replace(m):
 block=m.group(0)
 if prop not in block:return block
 em=en_re.search(block)
 if not em:return block
 source=html.unescape(em.group(1).decode('utf-8'))
 if source not in updates:return block
 sm=sv_re.search(block)
 if not sm:raise RuntimeError('missing Swedish target')
 counts[source]+=1
 return block[:sm.start(1)]+html.escape(updates[source],quote=False).encode()+block[sm.end(1):]
updated,_=pat.subn(replace,raw)
if any(x!=1 for x in counts.values()):raise RuntimeError('expected one Genius TM unit per changed source: '+repr({k:v for k,v in counts.items() if v!=1}))
tmx.write_bytes(updated)
report={'component':'genius/master/help','review_batch':6,'reviewed_semantic_pairs':16,'changed_pairs':10,'unchanged_semantic_pairs':6,'tm_project_pairs_updated':10,'new_pairs_added':0,'missing_pairs':0,'wrong_pairs':0,'code_examples_excluded':9,'project':'gnome:reviewed/genius/master/help','tmx_sha256':hashlib.sha256(updated).hexdigest(),'tmx_bytes':len(updated),'updated_pair_count_by_source':counts}
(batch/'tm-update-part-6.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='updated_pair_count_by_source'},ensure_ascii=False,indent=2))
