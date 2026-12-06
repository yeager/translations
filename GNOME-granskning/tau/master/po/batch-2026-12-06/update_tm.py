from pathlib import Path
import hashlib, html, json, re
import xml.etree.ElementTree as ET
import polib

archive = Path('/home/yeager/.codex/worktrees/gnome-batch48-publish/GNOME-granskning/tau/master/po')
batch = archive / 'batch-2026-12-06'
tm_path = Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
project = 'gnome:reviewed/tau/master/po'
po = polib.pofile(str(archive / 'tau.master.sv.reviewed.po'))
rows = [e for e in po if e.msgid and not e.obsolete]
pairs = list(dict.fromkeys((e.msgid, e.msgstr) for e in rows))
assert len(rows) == 186 and len(pairs) == 183
raw = tm_path.read_bytes()
assert f'<prop type="project">{project}</prop>'.encode() not in raw
additions = []
for src, dst in pairs:
    additions.append('    <tu>\n'
        f'      <prop type="project">{project}</prop>\n'
        f'      <tuv xml:lang="en"><seg>{html.escape(src, quote=False)}</seg></tuv>\n'
        f'      <tuv xml:lang="sv"><seg>{html.escape(dst, quote=False)}</seg></tuv>\n'
        '    </tu>\n')
needle = b'</body>'
assert raw.count(needle) == 1
updated = raw.replace(needle, ''.join(additions).encode('utf-8') + needle)
tm_path.write_bytes(updated)

# Verify all project-scoped pairs exactly once and the entire TMX parses.
seen = {p: 0 for p in pairs}
project_tus = 0
total_tus = 0
unique_pairs = set()
for _, tu in ET.iterparse(tm_path, events=('end',)):
    if tu.tag != 'tu':
        continue
    total_tus += 1
    p = next((x.text for x in tu.findall('prop') if x.attrib.get('type') == 'project'), None)
    en = sv = None
    for tuv in tu.findall('tuv'):
        lang = tuv.attrib.get('{http://www.w3.org/XML/1998/namespace}lang')
        seg = tuv.findtext('seg') or ''
        if lang == 'en': en = seg
        elif lang == 'sv': sv = seg
    if en is not None and sv is not None:
        unique_pairs.add((en, sv))
    if p == project:
        project_tus += 1
        if (en, sv) in seen:
            seen[(en, sv)] += 1
        else:
            raise AssertionError(f'Unexpected pair under Tau project: {en!r}')
    tu.clear()
assert project_tus == len(pairs)
assert all(v == 1 for v in seen.values()), {k:v for k,v in seen.items() if v != 1}
report = {
    'component':'tau/master/po', 'project':project,
    'catalog_entries_reviewed':len(rows), 'unique_source_target_pairs':len(pairs),
    'project_units_added':len(pairs), 'project_units_updated':0,
    'missing_project_pairs_after_update':0, 'duplicate_project_pairs_after_update':0,
    'tmx_units_after':total_tus, 'tmx_unique_en_sv_pairs_after':len(unique_pairs),
    'tmx_bytes':len(updated), 'tmx_sha256':hashlib.sha256(updated).hexdigest(),
    'pushed_to_main':False, 'gitleaks_findings':None
}
(batch / 'tm-update-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
(batch / 'tm-hints-original.json').write_text((archive/'tm-hints-original.json').read_text(encoding='utf-8'),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
