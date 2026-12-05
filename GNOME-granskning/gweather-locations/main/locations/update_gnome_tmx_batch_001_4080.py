import hashlib, json, re
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
import polib

archive=Path(__file__).parent
tmx=Path('/home/yeager/.codex/worktrees/gnome-tm-libgda-main-20261204/sv-gnome.tmx')
review=json.loads((archive/'review-changes.json').read_text(encoding='utf-8'))
indices=set(review['reviewed_entry_indices'])
po=[e for e in polib.pofile(str(archive/'gweather-locations.main.sv.reviewed.po')) if not e.obsolete]
assert len(po)==4927 and len(indices)==4080
xml_lang='{http://www.w3.org/XML/1998/namespace}lang'
review_project='gnome:reviewed/gweather-locations/main/locations'
source_project='gnome:gweather-locations'
context='GNOME catalog: gweather-locations/main/locations'
desired={}
for i in sorted(indices):
 e=po[i-1]
 if not e.msgid or not e.msgstr: continue
 key=(e.msgid,e.msgctxt or '')
 if key in desired and desired[key]!=e.msgstr: raise SystemExit(f'Conflicting reviewed translation: {key!r}')
 desired[key]=e.msgstr
raw=tmx.read_text(encoding='utf-8')
tu_re=re.compile(r'(?s)<tu(?:\s[^>]*)?>.*?</tu>')
updates=[]; seen_review={}; source_updates=0; reviewed_updates=0; duplicates=[]
for m in tu_re.finditer(raw):
 block=m.group(0)
 if review_project not in block and source_project not in block: continue
 try: tu=ET.fromstring(block.strip())
 except ET.ParseError: continue
 props={el.attrib.get('type'):el.text or '' for el in tu.findall('prop')}
 project=props.get('project')
 if project not in {review_project,source_project}: continue
 en=next((x.findtext('seg') or '' for x in tu.findall('tuv') if x.attrib.get(xml_lang)=='en'),'')
 sv=next((x.findtext('seg') or '' for x in tu.findall('tuv') if x.attrib.get(xml_lang)=='sv'),'')
 gettext_context=props.get('gettext-context','')
 key=(en,gettext_context)
 if key not in desired: continue
 if project==review_project:
  if key in seen_review:
   if seen_review[key][1]!=sv: raise SystemExit(f'Conflicting reviewed TM duplicates {key!r}')
   duplicates.append((m.start(),m.end())); continue
  seen_review[key]=(m.start(),sv)
 # Keep generic source-project entries unchanged: same msgid can have distinct contextual meanings.
 if project==source_project: continue
 if sv==desired[key]: continue
 def replace_sv(mm): return mm.group(1)+escape(desired[key])+mm.group(2)
 newblock,count=re.subn(r'(<tuv xml:lang="sv"><seg>).*?(</seg></tuv>)',replace_sv,block,count=1,flags=re.S)
 if count!=1: raise SystemExit(f'Cannot update target {project} {key!r}')
 updates.append((m.start(),m.end(),newblock,project,key))
 if project==review_project: reviewed_updates+=1
 else: source_updates+=1
additions=[(key,sv) for key,sv in desired.items() if key not in seen_review]
ops=[(a,b,c) for a,b,c,*_ in updates]
ops.extend((a,b,'') for a,b in duplicates)
for a,b,c in sorted(ops,reverse=True): raw=raw[:a]+c+raw[b:]
rows=[]
for (en,gettext_context),sv in additions:
 props=(f'      <prop type="gettext-context">{escape(gettext_context)}</prop>\n' if gettext_context else '')
 rows.append('    <tu>\n'
  f'      <prop type="project">{review_project}</prop>\n'
  f'      <prop type="context">{context}</prop>\n'
  +props
  +f'      <tuv xml:lang="en"><seg>{escape(en)}</seg></tuv>\n'
  +f'      <tuv xml:lang="sv"><seg>{escape(sv)}</seg></tuv>\n'
  +'    </tu>')
if rows:
 marker='</body>'
 if raw.count(marker)!=1: raise SystemExit('TMX body close marker not unique')
 raw=raw.replace(marker,'\n'.join(rows)+'\n  </body>',1)
raw=re.sub(r'(creationdate=")[0-9]{8}T[0-9]{6}Z(")',lambda m:m.group(1)+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+m.group(2),raw,count=1)
ET.fromstring(raw)
tmx.write_text(raw,encoding='utf-8')
# Verify every reviewed segment represented exactly once with the approved Swedish target.
final={}
for m in tu_re.finditer(raw):
 block=m.group(0)
 if review_project not in block: continue
 tu=ET.fromstring(block.strip()); props={el.attrib.get('type'):el.text or '' for el in tu.findall('prop')}
 if props.get('project')!=review_project: continue
 en=next((x.findtext('seg') or '' for x in tu.findall('tuv') if x.attrib.get(xml_lang)=='en'),'')
 sv=next((x.findtext('seg') or '' for x in tu.findall('tuv') if x.attrib.get(xml_lang)=='sv'),'')
 key=(en,props.get('gettext-context',''))
 if key in final and final[key]!=sv: raise SystemExit(f'Conflicting final TM: {key!r}')
 final[key]=sv
missing=[k for k in desired if k not in final]
wrong=[(k,final.get(k),v) for k,v in desired.items() if final.get(k)!=v]
if missing or wrong: raise SystemExit(f'TMX review sync failed: missing={len(missing)} wrong={len(wrong)}')
report={'component':'gweather-locations/main/locations','reviewed_po_rows':len(indices),'reviewed_tmx_pairs':len(desired),'reviewed_units_added':len(additions),'reviewed_targets_updated':reviewed_updates,'generic_project_targets_updated':source_updates,'duplicate_reviewed_units_removed':len(duplicates),'reviewed_units_after':len(final),'verified_pairs':len(desired),'tmx_sha256':hashlib.sha256(raw.encode()).hexdigest(),'file_size_bytes':len(raw.encode()),'commit_pending':True}
(archive/'tmx-update-batch-001-4080.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
