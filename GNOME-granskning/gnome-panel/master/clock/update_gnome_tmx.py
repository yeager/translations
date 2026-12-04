from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from html import escape
from pathlib import Path
import xml.etree.ElementTree as ET

import polib

archive = Path(__file__).parent
reviewed_path = archive / 'gnome-panel.clock.master.sv.reviewed.po'
original_path = archive / 'gnome-panel.clock.master.sv.original.po'
tmx_path = Path('/home/yeager/.codex/worktrees/gnome-tm-libgda-main-20261204/sv-gnome.tmx')
tmx = tmx_path.read_text(encoding='utf-8')
XML_LANG = '{http://www.w3.org/XML/1998/namespace}lang'
review_project = 'gnome:reviewed/gnome-panel/master/clock'
context_label = 'GNOME catalog: gnome-panel/master/clock'
related_review_projects = {'gnome:reviewed/gnome-panel/master', 'gnome:reviewed/gnome-panel/master/fish'}

reviewed = polib.pofile(str(reviewed_path))
original = polib.pofile(str(original_path))
old_by_key = {(e.msgid, e.msgctxt or ''): e.msgstr for e in original if not e.obsolete and e.msgid}

def excluded_metadata(entry):
    if entry.msgid == 'translator-credits' or entry.msgctxt == '_':
        return True
    if '<year>' in entry.msgid and '<holder>' in entry.msgid:
        return True
    if '<firstname>' in entry.msgid or '<surname>' in entry.msgid:
        return True
    if entry.msgid in {'Paul Cutler', 'Sun Microsystems'} or entry.msgid.startswith('Dan Mueth <email>'):
        return True
    return False

desired = {}
changed_targets = {}
excluded = {'translator_credits': 0, 'external_image_reference': 0, 'copyright_and_author_metadata': 0}
for entry in reviewed:
    if entry.obsolete or not entry.msgid or not entry.msgstr:
        continue
    if excluded_metadata(entry):
        if entry.msgid == 'translator-credits': excluded['translator_credits'] += 1
        elif entry.msgctxt == '_' or entry.msgid.startswith("external ref="): excluded['external_image_reference'] += 1
        else: excluded['copyright_and_author_metadata'] += 1
        continue
    key = (entry.msgid, entry.msgctxt or '')
    if key in desired and desired[key] != entry.msgstr:
        raise SystemExit(f'Conflicting reviewed translation: {key!r}')
    desired[key] = entry.msgstr
    if old_by_key.get(key) != entry.msgstr:
        changed_targets[key] = entry.msgstr

unit_re = re.compile(r'(?s)<tu(?:\s[^>]*)?>.*?</tu>')
updates = []
seen_target_project = {}
seen_related = set()
for match in unit_re.finditer(tmx):
    raw = match.group(0)
    if 'gnome:reviewed/gnome-panel' not in raw:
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
    en, sv = values.get('en', ''), values.get('sv', '')
    gettext_context = props.get('gettext-context', '')
    key = (en, gettext_context)
    if project == review_project and key in desired:
        if key in seen_target_project and seen_target_project[key] != sv:
            raise SystemExit(f'Conflicting duplicate target-project TM units: {key!r}')
        seen_target_project[key] = sv
        if sv != desired[key]:
            pattern = re.compile(r'(<tuv\s+xml:lang="sv"><seg>).*?(</seg></tuv>)', re.S)
            new, count = pattern.subn(lambda m: m.group(1) + escape(desired[key]) + m.group(2), raw, count=1)
            if count != 1:
                raise SystemExit(f'Could not update reviewed TM target {key!r}')
            updates.append((match.start(), match.end(), new, 'target-project', key))
    elif project in related_review_projects and key in changed_targets:
        related_key = (project, key)
        seen_related.add(related_key)
        if sv != changed_targets[key]:
            pattern = re.compile(r'(<tuv\s+xml:lang="sv"><seg>).*?(</seg></tuv>)', re.S)
            new, count = pattern.subn(lambda m: m.group(1) + escape(changed_targets[key]) + m.group(2), raw, count=1)
            if count != 1:
                raise SystemExit(f'Could not update related reviewed TM target {project} {key!r}')
            updates.append((match.start(), match.end(), new, project, key))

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
for start, end, new, _, _ in sorted(updates, reverse=True):
    tmx = tmx[:start] + new + tmx[end:]
if append_rows:
    if tmx.count('</body>') != 1:
        raise SystemExit('TMX body marker is not unique')
    tmx = tmx.replace('</body>', '\n'.join(append_rows) + '\n  </body>', 1)
tmx = re.sub(r'(creationdate=")[0-9]{8}T[0-9]{6}Z(")', lambda m: m.group(1) + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + m.group(2), tmx, count=1)
ET.fromstring(tmx)
tmx_path.write_text(tmx, encoding='utf-8')

# Verify every selected pair under this catalog context and the related stale targets.
final = {}
for match in unit_re.finditer(tmx):
    raw = match.group(0)
    if review_project not in raw:
        continue
    tu = ET.fromstring(raw.strip())
    props = {el.attrib.get('type', ''): el.text or '' for el in tu.findall('prop')}
    if props.get('project') != review_project:
        continue
    values = {}
    for tuv in tu.findall('tuv'):
        seg = tuv.find('seg')
        if seg is not None:
            values[tuv.attrib.get(XML_LANG, '')] = ''.join(seg.itertext())
    key = (values.get('en', ''), props.get('gettext-context', ''))
    if key in final and final[key] != values.get('sv', ''):
        raise SystemExit(f'Conflicting final reviewed TM unit: {key!r}')
    final[key] = values.get('sv', '')
if len(final) != len(desired) or any(final.get(k) != v for k, v in desired.items()):
    raise SystemExit(f'TMX sync verification failed: expected={len(desired)} actual={len(final)}')
related_after = {}
for match in unit_re.finditer(tmx):
    raw = match.group(0)
    if 'gnome:reviewed/gnome-panel' not in raw:
        continue
    try: tu = ET.fromstring(raw.strip())
    except ET.ParseError: continue
    props = {el.attrib.get('type', ''): el.text or '' for el in tu.findall('prop')}
    project=props.get('project','')
    if project not in related_review_projects: continue
    vals={}
    for tuv in tu.findall('tuv'):
        seg=tuv.find('seg')
        if seg is not None:vals[tuv.attrib.get(XML_LANG,'')]=''.join(seg.itertext())
    key=(vals.get('en',''),props.get('gettext-context',''))
    if key in changed_targets: related_after[(project,key)]=vals.get('sv','')
related_wrong=[k for k,v in changed_targets.items() for project in related_review_projects if (project,(k[0],k[1])) in related_after and related_after[(project,(k[0],k[1]))]!=v]
if related_wrong: raise SystemExit(f'Related TM target verification failed: {related_wrong[:3]!r}')
report={
    'catalog':'gnome-panel/master/clock',
    'reviewed_po_rows':len([e for e in reviewed if not e.obsolete and e.msgid]),
    'reviewed_tmx_pairs':len(desired),
    'project_units_added':len(append_rows),
    'project_units_updated':sum(1 for x in updates if x[3]=='target-project'),
    'previously_reviewed_gnome_panel_targets_updated':sum(1 for x in updates if x[3] in related_review_projects),
    'reviewed_source_target_changes':len(changed_targets),
    'excluded_metadata':excluded,
    'verified_project_units_after':len(final),
    'tmx_sha256':hashlib.sha256(tmx.encode()).hexdigest(),
    'tmx_bytes':len(tmx.encode()),
    'tm_commit_pending':True
}
(archive/'tmx-update-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
