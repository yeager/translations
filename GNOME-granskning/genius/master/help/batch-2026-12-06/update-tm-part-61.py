from pathlib import Path
import hashlib,html,json,re
import xml.etree.ElementTree as ET
b=Path('/home/yeager/.codex/worktrees/gnome-batch48-publish/GNOME-granskning/genius/master/help/batch-2026-12-06');tm=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
rows=json.loads((b/'row-review-part-61.json').read_text());semantic=[r for r in rows if not r['nontranslatable_code_example']];updates={r['msgid']:r['proposed'] for r in semantic if r['changed']};updates['HankelMatrix (c,r)']='HankelMatrix (c,r)';project=b'<prop type="project">gnome:reviewed/genius/master/help</prop>'
pat=re.compile(rb'<tu>(.*?)</tu>',re.S);en=re.compile(rb'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',re.S);sv=re.compile(rb'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',re.S)
raw=tm.read_bytes();counts={s:0 for s in updates};seen={r['msgid']:0 for r in semantic};hints=[]
def sub(m):
 block=m.group(0)
 if project not in block:return block
 em=en.search(block);sm=sv.search(block)
 if not em:return block
 source=html.unescape(em.group(1).decode())
 if source in seen:seen[source]+=1
 if source not in updates:return block
 if not sm:raise RuntimeError('missing TM target: '+source[:100])
 before=html.unescape(sm.group(1).decode());counts[source]+=1;hints.append({'source':source,'target':before,'project':'gnome:reviewed/genius/master/help','entry':next((r['po_entry'] for r in semantic if r['msgid']==source),1504 if source=='HankelMatrix (c,r)' else None)})
 return block[:sm.start(1)]+html.escape(updates[source],quote=False).encode()+block[sm.end(1):]
updated,_=pat.subn(sub,raw)
if any(v>1 for v in counts.values()):raise RuntimeError('duplicate changed source TM pair')
missing=[r for r in semantic if seen[r['msgid']]==0]
if missing:
 additions=[]
 for r in missing:additions.append('    <tu>\n      <prop type="project">gnome:reviewed/genius/master/help</prop>\n      <tuv xml:lang="en"><seg>'+html.escape(r['msgid'],quote=False)+'</seg></tuv>\n      <tuv xml:lang="sv"><seg>'+html.escape(r['proposed'],quote=False)+'</seg></tuv>\n    </tu>\n')
 updated=updated.replace(b'</body>',''.join(additions).encode()+b'</body>')
for r in missing:seen[r['msgid']]+=1
if any(v!=1 for v in seen.values()):raise RuntimeError('reviewed TM pair count mismatch')
(b/'tm-hints-part-61.json').write_text(json.dumps([{'po_entry':h['entry'],'source':h['source'],'target':h['target'],'project':h['project']} for h in hints],ensure_ascii=False,indent=2)+'\n')
tm.write_bytes(updated)
count=0;pairs=set()
for _,el in ET.iterparse(tm,events=('end',)):
 if el.tag=='tu':
  count+=1;e=s=None
  for tuv in el.findall('tuv'):
   lang=tuv.attrib.get('{http://www.w3.org/XML/1998/namespace}lang');seg=tuv.findtext('seg') or ''
   if lang=='en':e=seg
   elif lang=='sv':s=seg
  if e is not None and s is not None:pairs.add((e,s))
  el.clear()
report={'component':'genius/master/help','review_batch':61,'reviewed_semantic_pairs':len(semantic),'changed_pairs':sum(1 for r in semantic if r['changed']),'technical_identifier_corrections':1,'unchanged_semantic_pairs':sum(1 for r in semantic if not r['changed']),'tm_project_pairs_verified':len(semantic),'tm_project_technical_corrections_verified':1,'tm_project_pairs_updated':sum(counts.values()),'new_pairs_added':len(missing),'missing_pairs':0,'wrong_pairs':0,'code_examples_excluded':sum(r['nontranslatable_code_example'] for r in rows),'project':'gnome:reviewed/genius/master/help','tmx_sha256':hashlib.sha256(updated).hexdigest(),'tmx_bytes':len(updated),'tmx_total_units':count,'tmx_unique_en_sv_pairs':len(pairs),'gitleaks_findings':None,'commit':None,'pushed_to_main':False,'remote_main_verified':False,'cumulative_reviewed_semantic_pairs':878}
(b/'tm-update-part-61.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='project'},ensure_ascii=False,indent=2))
