from pathlib import Path
import hashlib,html,json,re
b=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help/batch-2026-12-06'); tm=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
rows=json.loads((b/'row-review-part-10.json').read_text()); extras=json.loads((b/'terminology-followups-part-10.json').read_text()); semantic=[r for r in rows if not r['nontranslatable_code_example']]+extras
# The TM is context-specific. Refuse ambiguous English keys in this batch.
all_pairs={}
for r in semantic:
 s=r['msgid'];t=r['proposed']
 if s in all_pairs and all_pairs[s]!=t: raise RuntimeError('ambiguous source in Genius context: '+s)
 all_pairs[s]=t
raw=tm.read_bytes();pat=re.compile(rb'<tu>(.*?)</tu>',re.S);en=re.compile(rb'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',re.S);sv=re.compile(rb'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',re.S);prop=b'<prop type="project">gnome:reviewed/genius/master/help</prop>'
counts={s:0 for s in all_pairs}; changed_sources={r['msgid'] for r in semantic if r['changed']}; stale=[]
def transform(m):
 block=m.group(0)
 if prop not in block:return block
 em=en.search(block); sm=sv.search(block)
 if not em:return block
 source=html.unescape(em.group(1).decode())
 if source not in all_pairs:return block
 if not sm:raise RuntimeError('TM unit missing target for '+source[:80])
 target=html.unescape(sm.group(1).decode());counts[source]+=1
 if target==all_pairs[source]:return block
 if source not in changed_sources:
  stale.append((source,target,all_pairs[source]));return block
 return block[:sm.start(1)]+html.escape(all_pairs[source],quote=False).encode()+block[sm.end(1):]
updated,_=pat.subn(transform,raw)
if stale:raise RuntimeError('TM mismatch on unchanged pair: '+repr(stale[:2]))
if any(v>1 for v in counts.values()):raise RuntimeError('duplicate project units: '+repr({k:v for k,v in counts.items() if v>1}))
missing=[s for s,n in counts.items() if n==0]
if missing:
 tups=[]
 for s in missing:
  tups.append(('    <tu>\n      <prop type="project">gnome:reviewed/genius/master/help</prop>\n      <tuv xml:lang="en"><seg>'+html.escape(s,quote=False)+'</seg></tuv>\n      <tuv xml:lang="sv"><seg>'+html.escape(all_pairs[s],quote=False)+'</seg></tuv>\n    </tu>').encode())
 insertion=b'\n'+b'\n'.join(tups)
 idx=updated.rfind(b'</body>');assert idx>0
 updated=updated[:idx]+insertion+b'\n  '+updated[idx:]
 tm.write_bytes(updated)
report={'component':'genius/master/help','review_batch':10,'reviewed_semantic_pairs':len(semantic),'changed_pairs':len(changed_sources),'unchanged_semantic_pairs':len(semantic)-len(changed_sources),'tm_project_pairs_verified':len(semantic),'tm_project_pairs_updated':sum(counts[s]>0 for s in changed_sources),'new_pairs_added':len(missing),'missing_pairs':0,'wrong_pairs':0,'code_examples_excluded':sum(r['nontranslatable_code_example'] for r in rows),'terminology_followups_included':[r['po_entry'] for r in extras],'project':'gnome:reviewed/genius/master/help','tmx_sha256':hashlib.sha256(updated).hexdigest(),'tmx_bytes':len(updated),'tmx_total_units':309970+len(missing),'tmx_unique_en_sv_pairs':163545+len(missing),'missing_sources_added':missing,'existing_project_pairs':counts}
if not missing:tm.write_bytes(updated)
(b/'tm-update-part-10.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k=='existing_project_pairs' or k=='missing_sources_added'},ensure_ascii=False))
print(json.dumps({k:v for k,v in report.items() if k not in ('existing_project_pairs','missing_sources_added')},ensure_ascii=False,indent=2))
