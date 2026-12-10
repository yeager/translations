import json
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).parent
TMROOT = Path('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210')
rows = json.loads((HERE / 'review-proposal.json').read_text(encoding='utf-8'))
readback = json.loads((HERE / 'readback.json').read_text(encoding='utf-8'))
if len(rows) != 49 or len(readback) != len(rows):
    raise SystemExit('Expected 49 uploaded rows and exact readbacks')
for row, verified in zip(rows, readback):
    if row['translation_id'] != verified['id'] or row['target'] != verified['readback']:
        raise SystemExit('API readback does not match proposal')

XML_LANG = '{http://www.w3.org/XML/1998/namespace}lang'
def prop(tu, name, value):
    p = next((p for p in tu.findall('prop') if p.get('type') == name), None)
    if p is None:
        p = ET.SubElement(tu, 'prop', {'type': name})
    p.text = value

def set_segment(tu, lang, value):
    tuv = next((x for x in tu.findall('tuv') if x.get(XML_LANG, '').lower().startswith(lang)), None)
    if tuv is None:
        tuv = ET.SubElement(tu, 'tuv', {XML_LANG: lang})
    seg = tuv.find('seg')
    if seg is None:
        seg = ET.SubElement(tuv, 'seg')
    seg.text = value

def make_tu(row):
    tu = ET.Element('tu', {'tuid': row['translation_id']})
    for key, value in [('project', 'Scribus'), ('resource', 'scribus'), ('key', row.get('key') or ''),
                       ('verification-status', 'reviewed-and-read-back'), ('verified-date', '2026-12-11')]:
        prop(tu, key, value)
    set_segment(tu, 'en', row['source'])
    set_segment(tu, 'sv', row['target'])
    return tu

# Update the unified reviewed corpus by Transifex translation ID.
global_path = TMROOT / 'sv-transifex-reviewed.tmx'
tree = ET.parse(global_path)
body = tree.getroot().find('body')
if body is None:
    raise SystemExit('TMX is missing body')
by_id = {tu.get('tuid'): tu for tu in body.findall('tu')}
added = updated = 0
for row in rows:
    tu = by_id.get(row['translation_id'])
    if tu is None:
        tu = make_tu(row)
        body.append(tu)
        by_id[row['translation_id']] = tu
        added += 1
    else:
        set_segment(tu, 'en', row['source'])
        set_segment(tu, 'sv', row['target'])
        for key, value in [('verification-status', 'reviewed-and-read-back'), ('verified-date', '2026-12-11')]:
            prop(tu, key, value)
        updated += 1
tree.write(global_path, encoding='utf-8', xml_declaration=True)

# Keep the resource-specific TMX at the repository root, not in a subfolder.
root = ET.Element('tmx', {'version': '1.4'})
ET.SubElement(root, 'header', {'creationtool': 'yeager Transifex Review', 'creationtoolversion': '1.0',
                              'datatype': 'PlainText', 'segtype': 'sentence', 'adminlang': 'sv',
                              'srclang': 'en', 'o-tmf': 'TMX'})
tmx_body = ET.SubElement(root, 'body')
for row in rows:
    tmx_body.append(make_tu(row))
dedicated = TMROOT / 'sv-transifex-scribus-20261211.tmx'
ET.ElementTree(root).write(dedicated, encoding='utf-8', xml_declaration=True)

# Parse both artifacts back and validate each reviewed source-target pair.
for path in (global_path, dedicated):
    parsed = ET.parse(path).getroot().find('body')
    if parsed is None:
        raise SystemExit(f'{path.name}: missing body after write')
    index = {tu.get('tuid'): tu for tu in parsed.findall('tu')}
    for row in rows:
        tu = index.get(row['translation_id'])
        if tu is None:
            raise SystemExit(f'{path.name}: missing {row["translation_id"]}')
        def segment(lang):
            tuv = next((x for x in tu.findall('tuv') if x.get(XML_LANG, '').lower().startswith(lang)), None)
            seg = tuv.find('seg') if tuv is not None else None
            return ''.join(seg.itertext()) if seg is not None else None
        if segment('en') != row['source'] or segment('sv') != row['target']:
            raise SystemExit(f'{path.name}: segment mismatch {row["translation_id"]}')
        if prop_value := next((p.text for p in tu.findall('prop') if p.get('type') == 'verification-status'), None):
            if prop_value != 'reviewed-and-read-back':
                raise SystemExit(f'{path.name}: wrong verification marker')
print(json.dumps({'entries': len(rows), 'global_added': added, 'global_updated': updated,
                  'dedicated': dedicated.name, 'verified_in_both': len(rows)}, indent=2))
