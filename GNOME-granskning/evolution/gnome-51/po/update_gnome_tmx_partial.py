from __future__ import annotations

from datetime import datetime, timezone
from html import escape
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

import polib

archive = Path(__file__).parent
reviewed = polib.pofile(str(archive / 'evolution.gnome-51.sv.reviewed.po'))
original = polib.pofile(str(archive / 'evolution.gnome-51.sv.original.po'))
tmx_path = Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
tmx = tmx_path.read_text(encoding='utf-8')
XML_LANG = '{http://www.w3.org/XML/1998/namespace}lang'
review_project = 'gnome:reviewed/evolution/gnome-51/po/partial-2026-12-05'
context_label = 'GNOME catalog: evolution/gnome-51/po; partial row review 2026-12-05'
review_manifest = json.loads((archive / 'row-review-progress.json').read_text(encoding='utf-8'))
reviewed_indices = {row['po_index'] for row in review_manifest['reviewed_keys']}
related_review_projects = {'gnome:reviewed/evolution/master/po', 'gnome:reviewed/evolution/master'}
base_evolution_projects = {'gnome:evolution'}
old = {(e.msgctxt, e.msgid): e for e in original if e.msgid and not e.obsolete}
desired: dict[tuple[str, str], str] = {}
changed_targets: dict[tuple[str, str], str] = {}
changed_entries = 0
excluded_metadata = {'translator_credits': 0, 'external_image_reference': 0, 'copyright_and_author_metadata': 0}

for entry_index, entry in enumerate(reviewed):
    if entry.obsolete or not entry.msgid or entry_index not in reviewed_indices:
        continue
    before = old.get((entry.msgctxt, entry.msgid))
    is_changed = before is None or entry.msgstr != before.msgstr or entry.msgstr_plural != before.msgstr_plural
    if is_changed:
        changed_entries += 1
    if entry.msgid == 'translator-credits':
        excluded_metadata['translator_credits'] += 1
        continue
    if entry.msgctxt == '_' or entry.msgid.startswith('external ref='):
        excluded_metadata['external_image_reference'] += 1
        continue
    # Add only reviewed target pairs; never infer or import unchanged, unchecked catalog rows.
    if entry.msgid_plural:
        for idx, source in ((0, entry.msgid), (1, entry.msgid_plural)):
            target = entry.msgstr_plural.get(idx, '')
            if target:
                key = (source, entry.msgctxt or '')
                desired[key] = target
                old_target = (before.msgstr_plural.get(idx, '') if before and before.msgstr_plural else '')
                if is_changed and target != old_target:
                    changed_targets[key] = target
    elif entry.msgstr:
        key = (entry.msgid, entry.msgctxt or '')
        desired[key] = entry.msgstr
        if is_changed and (before is None or entry.msgstr != before.msgstr):
            changed_targets[key] = entry.msgstr

unit_re = re.compile(r'(?s)<tu(?:\s[^>]*)?>.*?</tu>')
updates = []
seen_target_project = {}
review_project_updates = []
prior_evolution_updates = []
for match in unit_re.finditer(tmx):
    raw = match.group(0)
    if 'evolution' not in raw.casefold():
        continue
    try:
        tu = ET.fromstring(raw.strip())
    except ET.ParseError:
        continue
    props = {el.attrib.get('type', ''): el.text or '' for el in tu.findall('prop')}
    project = props.get('project', '')
    values = {}
    for tuv in tu.findall('tuv'):
        seg = tuv.find('seg')
        if seg is not None:
            values[tuv.attrib.get(XML_LANG, '')] = ''.join(seg.itertext())
    key = (values.get('en', ''), props.get('gettext-context', ''))
    is_related_evolution = (project in related_review_projects or project in base_evolution_projects
                            or bool(re.fullmatch(r'gnome:reviewed/evolution(?:/.*)?', project, re.I)))
    target = desired.get(key) if project == review_project else changed_targets.get(key)
    if project == review_project and key in desired:
        if values.get('sv', '') != target:
            pattern = re.compile(r'(<tuv\s+xml:lang="sv"><seg>).*?(</seg></tuv>)', re.S)
            updated, count = pattern.subn(lambda m: m.group(1) + escape(target) + m.group(2), raw, count=1)
            if count != 1:
                raise SystemExit(f'Could not update current reviewed TM unit: {project} {key!r}')
            updates.append((match.start(), match.end(), updated, project, key))
            review_project_updates.append((project, key))
        seen_target_project[key] = target
    elif is_related_evolution and key in changed_targets and values.get('sv', '') != target:
        pattern = re.compile(r'(<tuv\s+xml:lang="sv"><seg>).*?(</seg></tuv>)', re.S)
        updated, count = pattern.subn(lambda m: m.group(1) + escape(target) + m.group(2), raw, count=1)
        if count != 1:
            raise SystemExit(f'Could not update previous Evolution TM unit: {project} {key!r}')
        updates.append((match.start(), match.end(), updated, project, key))
        prior_evolution_updates.append((project, key))

missing = [(key, target) for key, target in desired.items() if key not in seen_target_project]
append_rows = []
for (en, gettext_context), sv in missing:
    ctx_prop = f'      <prop type="gettext-context">{escape(gettext_context)}</prop>\n' if gettext_context else ''
    append_rows.append(
        '    <tu>\n'
        f'      <prop type="project">{review_project}</prop>\n'
        f'      <prop type="context">{context_label}</prop>\n'
        + ctx_prop
        + f'      <tuv xml:lang="en"><seg>{escape(en)}</seg></tuv>\n'
        + f'      <tuv xml:lang="sv"><seg>{escape(sv)}</seg></tuv>\n'
        + '    </tu>'
    )
if updates:
    parts = []
    cursor = 0
    for start, end, updated, _, _ in sorted(updates):
        if start < cursor:
            raise SystemExit('Overlapping TMX update spans')
        parts.extend((tmx[cursor:start], updated))
        cursor = end
    parts.append(tmx[cursor:])
    tmx = ''.join(parts)
if append_rows:
    if tmx.count('</body>') != 1:
        raise SystemExit('TMX body marker is not unique')
    tmx = tmx.replace('</body>', '\n'.join(append_rows) + '\n  </body>', 1)
tmx = re.sub(r'(creationdate=")[0-9]{8}T[0-9]{6}Z(")', lambda m: m.group(1) + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + m.group(2), tmx, count=1)
ET.fromstring(tmx)
new_path = tmx_path.with_name('.sv-gnome.tmx.evolution-partial-new')
new_path.write_text(tmx, encoding='utf-8')
# Confirm the candidate before atomically replacing the TMX.
check_text = new_path.read_text(encoding='utf-8')
final = {}
for match in unit_re.finditer(check_text):
    raw = match.group(0)
    tu = ET.fromstring(raw.strip())
    props = {el.attrib.get('type', ''): el.text or '' for el in tu.findall('prop')}
    if props.get('project') != review_project:
        continue
    vals = {}
    for tuv in tu.findall('tuv'):
        seg = tuv.find('seg')
        if seg is not None:
            vals[tuv.attrib.get(XML_LANG, '')] = ''.join(seg.itertext())
    key = (vals.get('en', ''), props.get('gettext-context', ''))
    if key in final and final[key] != vals.get('sv', ''):
        raise SystemExit(f'Conflicting candidate TM units: {key!r}')
    final[key] = vals.get('sv', '')
if len(final) != len(desired) or any(final.get(k) != v for k, v in desired.items()):
    raise SystemExit(f'TMX sync verification failed: expected {len(desired)} pairs, got {len(final)}')
new_path.replace(tmx_path)
report = {
    'catalog': 'evolution/gnome-51/po (partial review)',
    'reviewed_catalog_entries': len(reviewed_indices),
    'corrected_catalog_entries': changed_entries,
    'reviewed_tmx_pairs': len(desired),
    'project_units_added': len(append_rows),
    'project_units_updated': len(review_project_updates),
    'previously_reviewed_evolution_targets_updated': len(prior_evolution_updates),
    'previous_evolution_units_updated': len(prior_evolution_updates),
    'reviewed_source_target_changes': len(changed_targets),
    'excluded_metadata': excluded_metadata,
    'verified_project_units_after': len(final),
    'unreviewed_catalog_entries': 6388 - len(reviewed_indices),
    'tmx_sha256': hashlib.sha256(tmx.encode()).hexdigest(),
    'tmx_bytes': len(tmx.encode()),
    'tm_commit_pending': True,
}
(archive / 'tmx-update-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(report, ensure_ascii=False, indent=2))
