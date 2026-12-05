import hashlib,html,json,re
from pathlib import Path
from lxml import etree
import polib
root=Path(__file__).parent
tmx=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
po=polib.pofile(str(root/'evolution.gnome-51.sv.reviewed.po'))
manifest=json.loads((root/'row-review-progress.json').read_text())
rows=[r for r in manifest['reviewed_keys'] if r.get('batch')=='batch-21']
if len(rows)!=80:raise SystemExit(f'Expected 80 batch rows, got {len(rows)}')
project='gnome:reviewed/evolution/gnome-51/po/partial-2026-12-05'
context='GNOME catalog: evolution/gnome-51/po; partial row review 2026-12-05'
def prop(n,k):
 for x in n.findall('prop'):
  if x.get('type')==k:return x.text or ''
 return ''
def seg(n,lang):
 for x in n.findall('tuv'):
  if x.get('{http://www.w3.org/XML/1998/namespace}lang')==lang:
   s=x.find('seg');return ''.join(s.itertext()) if s is not None else ''
 return ''
def forms(e):return [(e.msgid,e.msgstr)] if not e.msgid_plural else [(e.msgid,e.msgstr_plural.get(0,'')),(e.msgid_plural,e.msgstr_plural.get(1,''))]
raw=tmx.read_bytes();unit_re=re.compile(rb'<tu\b[^>]*>.*?</tu>',re.S)
seen=set();p_units_before=0;gnome_tus_before=0;gnome_pairs_before=set()
for m in unit_re.finditer(raw):
 n=etree.fromstring(m.group(0));pr=prop(n,'project');pair=(seg(n,'en'),seg(n,'sv'))
 if pr==project:p_units_before+=1;seen.add(pair)
 if pr.startswith('gnome:'):gnome_tus_before+=1;gnome_pairs_before.add(pair)
expected=set()
for r in rows:
 for en,sv in forms(po[r['po_index']]):
  if en and sv:expected.add((en,sv))
missing=expected-seen;units=[]
for en,sv in sorted(missing):
 units.append(('    <tu>\n'
  f'      <prop type="project">{html.escape(project,quote=False)}</prop>\n'
  f'      <prop type="context">{html.escape(context,quote=False)}</prop>\n'
  f'      <tuv xml:lang="en"><seg>{html.escape(en,quote=False)}</seg></tuv>\n'
  f'      <tuv xml:lang="sv"><seg>{html.escape(sv,quote=False)}</seg></tuv>\n'
  '    </tu>').encode())
if units:
 if b'  </body>' not in raw:raise SystemExit('TMX closing body tag not found')
 raw=raw.replace(b'  </body>',b'\n'.join(units)+b'\n  </body>',1)
raw=re.sub(rb'(creationdate=")[0-9]{8}T[0-9]{6}Z(")',rb'\g<1>20261205T161000Z\2',raw,count=1)
tmx.write_bytes(raw)
project_after=0;verified=set();gnome_after=0;gnome_pairs=set()
for _,n in etree.iterparse(str(tmx),events=('end',),tag='tu'):
 pr=prop(n,'project');pair=(seg(n,'en'),seg(n,'sv'))
 if pr==project:project_after+=1;verified.add(pair)
 if pr.startswith('gnome:'):gnome_after+=1;gnome_pairs.add(pair)
 n.clear()
missing_after=expected-verified
if missing_after:raise SystemExit(f'{len(missing_after)} reviewed pairs absent from TM')
report={'catalog':'evolution/gnome-51/po partial review','batch':'batch-21','reviewed_po_rows':len(rows),'translation_forms_seen':sum(len(forms(po[r['po_index']])) for r in rows),'new_project_units_added':len(units),'project_units_before':p_units_before,'project_units_after':project_after,'project_unique_pairs_after':len(verified),'batch_pairs_expected':len(expected),'batch_pairs_verified':len(expected-missing_after),'missing_reviewed_pairs':len(missing_after),'generic_evolution_units_changed':0,'note':'Reviewed Evolution translations are stored in the GNOME-51 project-specific TM context; ambiguous generic entries remain unchanged.','gnome_tus_before':gnome_tus_before,'gnome_tus_after':gnome_after,'gnome_unique_source_target_pairs_after':len(gnome_pairs),'tmx_sha256':hashlib.sha256(raw).hexdigest(),'tmx_bytes':len(raw),'tm_commit_pending':True}
(root/'tmx-update-batch-21-2026-12-05.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
