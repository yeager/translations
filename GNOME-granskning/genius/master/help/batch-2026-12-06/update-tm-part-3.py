from __future__ import annotations
import hashlib, html, json, re
from pathlib import Path
import polib

archive=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205')
tmrepo=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm')
base=archive/'GNOME-granskning/genius/master/help'
tmx=tmrepo/'sv-gnome.tmx'
po=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'))
entries=[e for e in po if not e.obsolete]
rows=json.loads((base/'batch-2026-12-06/review-changes-part-3.json').read_text())
updates={entries[r['entry']-1].msgid:entries[r['entry']-1].msgstr for r in rows if r['decision']=='changed'}
assert len(updates)==15
raw=tmx.read_bytes()
counts={s:0 for s in updates}
pat=re.compile(rb'<tu>(.*?)</tu>',re.S)
en_re=re.compile(rb'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',re.S)
sv_re=re.compile(rb'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',re.S)
prop=b'<prop type="project">gnome:reviewed/genius/master/help</prop>'
def replace(m):
 block=m.group(0)
 if prop not in block:return block
 em=en_re.search(block)
 if not em:return block
 source=html.unescape(em.group(1).decode('utf-8'))
 if source not in updates:return block
 sm=sv_re.search(block)
 if not sm:raise RuntimeError('missing sv target for '+source[:100])
 old=html.unescape(sm.group(1).decode('utf-8'))
 new=updates[source]
 if old==new:
  counts[source]+=1
  return block
 enc=html.escape(new,quote=False).encode('utf-8')
 block=block[:sm.start(1)]+enc+block[sm.end(1):]
 counts[source]+=1
 return block
updated,n=pat.subn(replace,raw)
assert n>0
missing=[s for s,c in counts.items() if c!=1]
if missing:raise RuntimeError('TM project pair count not exactly one: '+repr([(s[:80],counts[s]) for s in missing]))
tmx.write_bytes(updated)
sha=hashlib.sha256(updated).hexdigest()
report={'component':'genius/master/help','review_batch':3,'reviewed_semantic_pairs':19,'changed_pairs':len(updates),'tm_project_pairs_updated':sum(counts.values()),'new_pairs_added':0,'missing_pairs':0,'wrong_pairs':0,'project':'gnome:reviewed/genius/master/help','tmx_sha256':sha,'tmx_bytes':len(updated),'updated_pair_count_by_source':counts}
(base/'batch-2026-12-06/tm-update-part-3.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='updated_pair_count_by_source'},ensure_ascii=False,indent=2))
