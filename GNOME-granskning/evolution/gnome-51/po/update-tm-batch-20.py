import hashlib
import html
import json
import re
from pathlib import Path
from lxml import etree
import polib

root = Path(__file__).parent
tmx_path = Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
po = polib.pofile(str(root / 'evolution.gnome-51.sv.reviewed.po'))
manifest = json.loads((root / 'row-review-progress.json').read_text())
new_rows = [r for r in manifest['reviewed_keys'] if r.get('batch') == 'batch-20']
if len(new_rows) != 80:
    raise SystemExit(f'Expected 80 batch-20 rows, found {len(new_rows)}')
project = 'gnome:reviewed/evolution/gnome-51/po/partial-2026-12-05'
context = 'GNOME catalog: evolution/gnome-51/po; partial row review 2026-12-05'

def forms(entry):
    if entry.msgid_plural:
        return [(entry.msgid, entry.msgstr_plural.get(0, '')),
                (entry.msgid_plural, entry.msgstr_plural.get(1, ''))]
    return [(entry.msgid, entry.msgstr)]

def prop(node, name):
    for item in node.findall('prop'):
        if item.get('type') == name:
            return item.text or ''
    return ''

def segment(node, lang):
    for tuv in node.findall('tuv'):
        if tuv.get('{http://www.w3.org/XML/1998/namespace}lang') == lang:
            seg = tuv.find('seg')
            return ''.join(seg.itertext()) if seg is not None else ''
    return ''

def esc(s):
    return html.escape(s, quote=False)

raw = tmx_path.read_bytes()
unit_re = re.compile(rb'<tu\b[^>]*>.*?</tu>', re.S)
seen = set()
project_units_before = 0
gnome_tus_before = 0
gnome_pairs_before = set()
for match in unit_re.finditer(raw):
    node = etree.fromstring(match.group(0))
    proj = prop(node, 'project')
    en = segment(node, 'en')
    sv = segment(node, 'sv')
    if proj == project:
        project_units_before += 1
        seen.add((en, sv))
    if proj.startswith('gnome:'):
        gnome_tus_before += 1
        gnome_pairs_before.add((en, sv))

expected = set()
for row in new_rows:
    entry = po[row['po_index']]
    for en, sv in forms(entry):
        if en and sv:
            expected.add((en, sv))
missing_before = expected - seen
units = []
for en, sv in sorted(missing_before):
    units.append((
        '    <tu>\n'
        f'      <prop type="project">{esc(project)}</prop>\n'
        f'      <prop type="context">{esc(context)}</prop>\n'
        f'      <tuv xml:lang="en"><seg>{esc(en)}</seg></tuv>\n'
        f'      <tuv xml:lang="sv"><seg>{esc(sv)}</seg></tuv>\n'
        '    </tu>'
    ).encode('utf-8'))
if units:
    marker = b'  </body>'
    if marker not in raw:
        raise SystemExit('TMX closing body tag not found')
    raw = raw.replace(marker, b'\n'.join(units) + b'\n' + marker, 1)
raw = re.sub(rb'(creationdate=")[0-9]{8}T[0-9]{6}Z(")', rb'\g<1>20261205T154500Z\2', raw, count=1)
tmx_path.write_bytes(raw)

# Parse the complete output and verify the full reviewed subset.
project_units_after = 0
verified = set()
gnome_tus_after = 0
gnome_pairs_after = set()
for _, node in etree.iterparse(str(tmx_path), events=('end',), tag='tu'):
    proj = prop(node, 'project')
    pair = (segment(node, 'en'), segment(node, 'sv'))
    if proj == project:
        project_units_after += 1
        verified.add(pair)
    if proj.startswith('gnome:'):
        gnome_tus_after += 1
        gnome_pairs_after.add(pair)
    node.clear()
missing_after = expected - verified
if missing_after:
    raise SystemExit(f'{len(missing_after)} reviewed source/target pairs missing after update')
report = {
    'catalog': 'evolution/gnome-51/po partial review',
    'batch': 'batch-20',
    'new_reviewed_po_rows': len(new_rows),
    'translation_forms_seen': sum(len(forms(po[r['po_index']])) for r in new_rows),
    'new_project_units_added': len(units),
    'project_units_before': project_units_before,
    'project_units_after': project_units_after,
    'project_unique_pairs_after': len(verified),
    'expected_pairs_in_batch': len(expected),
    'verified_pairs_in_project': len(expected - missing_after),
    'missing_reviewed_pairs': len(missing_after),
    'generic_evolution_units_changed': 0,
    'note': 'Generic Evolution TM entries were left unchanged where source labels are context-dependent; reviewed translations are stored in the GNOME-51 project-specific TM context.',
    'gnome_tus_before': gnome_tus_before,
    'gnome_tus_after': gnome_tus_after,
    'gnome_unique_source_target_pairs_after': len(gnome_pairs_after),
    'tmx_sha256': hashlib.sha256(raw).hexdigest(),
    'tmx_bytes': len(raw),
    'tm_commit_pending': True,
}
(root / 'tmx-update-batch-20-2026-12-05.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(report, ensure_ascii=False, indent=2))
