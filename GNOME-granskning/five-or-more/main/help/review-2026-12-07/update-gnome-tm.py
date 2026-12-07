import hashlib, html, json, re
import xml.etree.ElementTree as ET
from pathlib import Path
import polib

archive = Path(__file__).parents[1]
batch = Path(__file__).parent
tmx = Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
project = 'gnome:reviewed/five-or-more/main/help'
po = polib.pofile(str(archive / 'five-or-more.main.help.sv.reviewed.po'))
entries = [e for e in po if e.msgid and e.msgid != 'translator-credits' and not e.obsolete]
pairs = list(dict.fromkeys((e.msgid, e.msgstr) for e in entries))
targets = dict(pairs)
assert len(entries) == 142 and len(pairs) == 141
raw = tmx.read_text(encoding='utf-8')
pat = re.compile(r'<tu>.*?</tu>', re.S)
existing = {}

def patch(match):
    block = match.group(0)
    prop = re.search(r'<prop type="project">(.*?)</prop>', block, re.S)
    if not prop or prop.group(1) != project:
        return block
    en = re.search(r'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>', block, re.S)
    sv = re.search(r'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>', block, re.S)
    if not en or not sv:
        return block
    src = html.unescape(en.group(1))
    tgt = html.unescape(sv.group(1))
    if src in targets:
        assert src not in existing, f'duplicate reviewed TM source: {src!r}'
        existing[src] = tgt
        return block[:sv.start(1)] + html.escape(targets[src], quote=False) + block[sv.end(1):]
    return block

updated, _ = pat.subn(patch, raw)
missing = [src for src in targets if src not in existing]
units = ''.join(
    '    <tu>\n'
    f'      <prop type="project">{project}</prop>\n'
    f'      <tuv xml:lang="en"><seg>{html.escape(src, quote=False)}</seg></tuv>\n'
    f'      <tuv xml:lang="sv"><seg>{html.escape(targets[src], quote=False)}</seg></tuv>\n'
    '    </tu>\n'
    for src in missing
)
assert updated.count('</body>') == 1
updated = updated.replace('</body>', units + '</body>', 1)
tmx.write_text(updated, encoding='utf-8')

verified = {}
total_units = 0
unique_pairs = set()
for _, tu in ET.iterparse(tmx, events=('end',)):
    if tu.tag != 'tu':
        continue
    total_units += 1
    props = {node.get('type'): ''.join(node.itertext()) for node in tu.findall('prop')}
    vals = {node.get('{http://www.w3.org/XML/1998/namespace}lang'): node.findtext('seg') or '' for node in tu.findall('tuv')}
    en, sv = vals.get('en'), vals.get('sv')
    if en is not None and sv is not None:
        unique_pairs.add((en, sv))
    if props.get('project') == project:
        assert en in targets and sv == targets[en], (en, sv, targets.get(en))
        assert en not in verified, f'duplicate project unit: {en!r}'
        verified[en] = sv
    tu.clear()
assert verified == targets
report = {
    'component': 'five-or-more/main/help', 'project': project,
    'reviewed_po_entries': len(entries), 'unique_reviewed_pairs': len(pairs),
    'reviewed_tmx_pairs_added': len(missing),
    'previous_project_units_updated': sum(existing.get(src) not in (None, targets[src]) for src in existing),
    'verified_project_units': len(verified), 'missing_pairs_after_update': 0,
    'duplicate_project_units': 0, 'tmx_units_after': total_units,
    'tmx_unique_en_sv_pairs_after': len(unique_pairs),
    'tmx_bytes': tmx.stat().st_size, 'tmx_sha256': hashlib.sha256(tmx.read_bytes()).hexdigest(),
    'pushed_to_main': False, 'gitleaks_findings': None,
}
(batch / 'tm-update-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(report, ensure_ascii=False, indent=2))
