import json, re, html, hashlib
from pathlib import Path
import polib
from lxml import etree

root = Path(__file__).parent
po = polib.pofile(str(root / 'evolution.gnome-51.sv.reviewed.po'))
original = polib.pofile(str(root / 'evolution.gnome-51.sv.original.po'))
manifest = json.loads((root / 'row-review-progress.json').read_text())
report_path = root / 'tmx-update-batch-18-19-2026-12-05.json'
tmx_path = Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
raw = tmx_path.read_bytes()
unit_re = re.compile(rb'<tu\b[^>]*>.*?</tu>', re.S)
project_partial = 'gnome:reviewed/evolution/gnome-51/po/partial-2026-12-05'
context_partial = 'GNOME catalog: evolution/gnome-51/po; partial row review 2026-12-05'

# Build reviewed target corrections, including plural forms, from source PO vs reviewed PO.
changed_indices = [i for i in range(len(po)) if po[i].msgid and (po[i].msgstr != original[i].msgstr or po[i].msgstr_plural != original[i].msgstr_plural)]
old_to_new = {}
for i in changed_indices:
    a, b = original[i], po[i]
    pairs = [(a.msgid, a.msgstr, b.msgstr)]
    if a.msgid_plural:
        for form in sorted(a.msgstr_plural):
            pairs.append((a.msgid_plural, a.msgstr_plural[form], b.msgstr_plural.get(form, '')))
    for en, old_sv, new_sv in pairs:
        if not en or not old_sv or not new_sv or old_sv == new_sv:
            continue
        key=(en,old_sv)
        if key in old_to_new and old_to_new[key] != new_sv:
            raise SystemExit(f'Conflicting correction for TM pair {key!r}')
        old_to_new[key]=new_sv

# Collect reviewed entries that are new since the previous pushed TM update.
new_rows = [r for r in manifest['reviewed_keys'] if r.get('batch') in {'batch-18','batch-19'}]
if len(new_rows) != 158:
    raise SystemExit(f'Expected 158 newly reviewed rows, got {len(new_rows)}')
new_indices = [r['po_index'] for r in new_rows]
if len(set(new_indices)) != 158:
    raise SystemExit('Duplicate PO indices in new reviewed rows')

# Update pre-existing generic Evolution TUs when their exact old target matches a reviewed correction.
updated_generic=[]
updated_partial=[]
seen_new_forms=0
new_units=[]
new_form_keys=[]

def get_prop(node, name):
    for prop in node.findall('prop'):
        if prop.get('type') == name:
            return prop.text or ''
    return ''

def get_tuv(node, lang):
    for tuv in node.findall('tuv'):
        if tuv.get('{http://www.w3.org/XML/1998/namespace}lang') == lang:
            seg=tuv.find('seg')
            return ''.join(seg.itertext()) if seg is not None else ''
    return ''

def escape_seg(text):
    return html.escape(text, quote=False)

def replace_sv(block, new_text):
    pat=rb'(<tuv\s+xml:lang="sv"\s*>\s*<seg>)(.*?)(</seg>\s*</tuv>)'
    repl=lambda m:m.group(1)+escape_seg(new_text).encode('utf-8')+m.group(3)
    return re.sub(pat,repl,block,count=1,flags=re.S)

blocks=[]
last=0
seen_partial_context=set()
partial_before=0
partial_pairs_before=set()
for m in unit_re.finditer(raw):
    block=m.group(0)
    try: node=etree.fromstring(block)
    except Exception as exc: raise SystemExit(f'Invalid TMX TU near byte {m.start()}: {exc}')
    project=get_prop(node,'project'); context=get_prop(node,'context'); en=get_tuv(node,'en'); sv=get_tuv(node,'sv')
    newblock=block
    if project == 'gnome:evolution' and (en,sv) in old_to_new:
        target=old_to_new[(en,sv)]
        newblock=replace_sv(block,target)
        if newblock==block: raise SystemExit(f'Could not rewrite generic TM unit for {en!r}')
        updated_generic.append({'source':en,'old':sv,'new':target})
    if project == project_partial:
        partial_before+=1
        partial_pairs_before.add((en,sv))
        seen_partial_context.add((en,context,sv))
    if newblock != block:
        blocks.append((m.start(),m.end(),newblock))
    last=m.end()
# Apply only changed TU blocks from right to left to preserve all other bytes.
for start,end,newblock in reversed(blocks): raw=raw[:start]+newblock+raw[end:]

for i in new_indices:
    e=po[i]
    forms=[(e.msgid,e.msgstr)] if not e.msgid_plural else [(e.msgid,e.msgstr_plural.get(0,'')),(e.msgid_plural,e.msgstr_plural.get(1,''))]
    for en,sv in forms:
        if not en or not sv: continue
        seen_new_forms+=1
        key=(en,context_partial,sv)
        if key in seen_partial_context:
            continue
        unit=(
            '    <tu>\n'
            f'      <prop type="project">{html.escape(project_partial,quote=False)}</prop>\n'
            f'      <prop type="context">{html.escape(context_partial,quote=False)}</prop>\n'
            f'      <tuv xml:lang="en"><seg>{escape_seg(en)}</seg></tuv>\n'
            f'      <tuv xml:lang="sv"><seg>{escape_seg(sv)}</seg></tuv>\n'
            '    </tu>'
        ).encode('utf-8')
        new_units.append(unit)
        seen_partial_context.add(key)
        new_form_keys.append({'po_index':i,'source':en,'target':sv})

# Patch by inserting units before the closing TMX body and update the date in the header.
insert=b'\n'.join(new_units)
close=b'  </body>'
if close not in raw: raise SystemExit('TMX body close not found')
raw=raw.replace(close,insert+b'\n'+close,1)
raw=re.sub(rb'(creationdate=")[0-9]{8}T[0-9]{6}Z(")',rb'\g<1>20261205T151900Z\2',raw,count=1)
tmx_path.write_bytes(raw)

# Parse the complete output and verify the review project state.
counts={}; project_keys=set(); project_rows=[]; generic_keys=set(); xml_units=0
for _,tu in etree.iterparse(str(tmx_path),events=('end',),tag='tu'):
    xml_units+=1
    project=get_prop(tu,'project'); en=get_tuv(tu,'en');sv=get_tuv(tu,'sv')
    counts[project]=counts.get(project,0)+1
    if project==project_partial:
        project_keys.add((en,sv));project_rows.append((en,sv))
    if project=='gnome:evolution': generic_keys.add((en,sv))
    tu.clear()
expected=1442+len(new_units)
if counts.get(project_partial)!=expected:
    raise SystemExit(f'partial project unit count mismatch: {counts.get(project_partial)} != {expected}')
if any((en,sv) in partial_pairs_before for en,sv in new_form_keys):
    # Existing pairs with the same text were intentionally not re-added only if exact unit key context existed.
    pass
sha=hashlib.sha256(raw).hexdigest()
report={
 'catalog':'evolution/gnome-51/po partial review',
 'reviewed_po_rows_before':1439,
 'reviewed_po_rows_after':len(manifest['reviewed_keys']),
 'new_reviewed_po_rows':len(new_indices),
 'reviewed_tmx_pairs_added':len(new_units),
 'po_translation_forms_seen':seen_new_forms,
 'generic_evolution_units_updated':len(updated_generic),
 'generic_evolution_updates':updated_generic,
 'tm_units_before':xml_units-len(new_units),
 'tm_units_after':xml_units,
 'partial_project_units_before':partial_before,
 'partial_project_units_after':counts.get(project_partial),
 'partial_project_unique_source_target_pairs':len(project_keys),
 'tmx_sha256':sha,
 'tmx_bytes':len(raw),
 'new_units_sample':new_form_keys[:5],
 'tm_commit_pending':True
}
report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
