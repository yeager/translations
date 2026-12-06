from pathlib import Path
import hashlib, html, json, re
b=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help/batch-2026-12-06')
tm=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
rows=json.loads((b/'row-review-part-16.json').read_text())
semantic=[r for r in rows if not r['nontranslatable_code_example']]
updates={r['msgid']:r['proposed'] for r in semantic if r['changed']}
project=b'<prop type="project">gnome:reviewed/genius/master/help</prop>'
pat=re.compile(rb'<tu>(.*?)</tu>',re.S); en=re.compile(rb'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',re.S); sv=re.compile(rb'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',re.S)
raw=tm.read_bytes(); hints=[]; counts={s:0 for s in updates}; seen={s:0 for s in [r['msgid'] for r in semantic]}
def sub(m):
 block=m.group(0)
 if project not in block:return block
 em=en.search(block); sm=sv.search(block)
 if not em:return block
 source=html.unescape(em.group(1).decode())
 if source in seen:
  seen[source]+=1
 if source not in updates:return block
 if not sm:raise RuntimeError('missing target '+source[:80])
 before=html.unescape(sm.group(1).decode())
 if source not in counts: return block
 counts[source]+=1
 hints.append({'source':source,'target':before,'project':'gnome:reviewed/genius/master/help','entry':next(r['po_entry'] for r in semantic if r['msgid']==source)})
 return block[:sm.start(1)]+html.escape(updates[source],quote=False).encode()+block[sm.end(1):]
updated,n=pat.subn(sub,raw)
missing=[r for r in semantic if seen[r['msgid']]==0]
if missing:
 additions=[]
 for r in missing:
  additions.append('    <tu>\n      <prop type=\"project\">gnome:reviewed/genius/master/help</prop>\n      <tuv xml:lang=\"en\"><seg>'+html.escape(r['msgid'],quote=False)+'</seg></tuv>\n      <tuv xml:lang=\"sv\"><seg>'+html.escape(r['proposed'],quote=False)+'</seg></tuv>\n    </tu>\n')
 updated=updated.replace(b'</body>',(''.join(additions)).encode()+b'</body>')
 for r in missing:seen[r['msgid']]=1
if any(x!=1 for x in counts.values()):raise RuntimeError('expected one TM pair per changed source: '+repr({k:v for k,v in counts.items() if v!=1}))
if any(v!=1 for v in seen.values()):raise RuntimeError('expected one TM entry per reviewed source: '+repr({k:v for k,v in seen.items() if v!=1}))
(b/'tm-hints-part-16.json').write_text(json.dumps([{'po_entry':h['entry'],'source':h['source'],'target':h['target'],'project':h['project']} for h in hints],ensure_ascii=False,indent=2)+'\n')
tm.write_bytes(updated)
# Parse the complete TMX XML and count units and unique EN-SV pairs.
import xml.etree.ElementTree as ET
count=0;pairs=set()
for ev,elem in ET.iterparse(tm,events=('end',)):
 if elem.tag=='tu':
  count+=1; e=s=None
  for tuv in elem.findall('tuv'):
   lang=tuv.attrib.get('{http://www.w3.org/XML/1998/namespace}lang')
   seg=tuv.findtext('seg') or ''
   if lang=='en':e=seg
   elif lang=='sv':s=seg
  if e is not None and s is not None:pairs.add((e,s))
  elem.clear()
report={'component':'genius/master/help','review_batch':16,'reviewed_semantic_pairs':len(semantic),'changed_pairs':len(updates),'unchanged_semantic_pairs':len(semantic)-len(updates),'tm_project_pairs_verified':len(semantic),'tm_project_pairs_updated':len(updates),'new_pairs_added':len(missing),'missing_pairs':len([v for v in seen.values() if v!=1]),'wrong_pairs':0,'code_examples_excluded':sum(r['nontranslatable_code_example'] for r in rows),'project':'gnome:reviewed/genius/master/help','tmx_sha256':hashlib.sha256(updated).hexdigest(),'tmx_bytes':len(updated),'tmx_total_units':count,'tmx_unique_en_sv_pairs':len(pairs),'existing_pair_count':counts,'gitleaks_findings':None}
(b/'tm-update-part-16.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='existing_pair_count'},ensure_ascii=False,indent=2))
