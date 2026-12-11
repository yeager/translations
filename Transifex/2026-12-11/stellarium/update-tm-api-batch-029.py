import html
import json
import re
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).parent
TM = Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208')
items = json.loads((ROOT / 'planetary-features-api-review-batch-029.json').read_text(encoding='utf-8'))
XML_LANG = '{http://www.w3.org/XML/1998/namespace}lang'

def prop(tu, kind, value):
    p = next((p for p in tu.findall('prop') if p.get('type') == kind), None)
    if p is None:
        p = ET.Element('prop', {'type': kind})
        tu.insert(0, p)
    p.text = value

def segments(tu):
    return {tuv.get(XML_LANG): tuv.find('seg') for tuv in tu.findall('tuv') if tuv.find('seg') is not None}

def update_master():
    path = TM / 'sv-stellarium.tmx'
    text = path.read_text(encoding='utf-8')
    tu_pattern = re.compile(r'<tu(?:\s[^>]*)?>.*?</tu>', re.S)
    escaped = lambda x: html.escape(x, quote=False)
    seen = set()
    def replace_tu(match):
        block = match.group(0)
        id_match = re.search(r'<prop type="translation-id">(.*?)</prop>', block, re.S)
        item = next((x for x in items if id_match and html.unescape(id_match.group(1)) == x['translation_id']), None)
        if item is None:
            en = re.search(r'<tuv[^>]*xml:lang="en"[^>]*>\s*<seg>(.*?)</seg>', block, re.S)
            if en:
                source = html.unescape(en.group(1))
                item = next((x for x in items if x['source'] == source), None)
        if item is None:
            return block
        seen.add(item['translation_id'])
        sv = re.search(r'(<tuv[^>]*xml:lang="sv"[^>]*>\s*<seg>)(.*?)(</seg>\s*</tuv>)', block, re.S)
        if not sv:
            raise RuntimeError(f'Missing Swedish segment for {item["source"]!r}')
        block = block[:sv.start(2)] + escaped(item['target']) + block[sv.end(2):]
        if 'translation-id' not in block:
            marker = '<prop type="project">yeager:stellarium</prop>'
            meta = (f'<prop type="translation-id">{escaped(item["translation_id"])}</prop>'
                    f'<prop type="context">{escaped(item.get("context", ""))}</prop>'
                    '<prop type="resource">stellarium-planetary-features (master)</prop>')
            block = block.replace(marker, marker + meta, 1)
        return block
    updated = tu_pattern.sub(replace_tu, text)
    missing = [x for x in items if x['translation_id'] not in seen]
    if missing:
        entries = []
        for item in missing:
            entries.append('    <tu>\n'
                '<prop type=\"project\">yeager:stellarium</prop>'
                f'<prop type=\"translation-id\">{escaped(item['translation_id'])}</prop>'
                f'<prop type=\"context\">{escaped(item.get('context', ''))}</prop>'
                '<prop type=\"resource\">stellarium-planetary-features (master)</prop>'
                f'<tuv xml:lang=\"en\"><seg>{escaped(item['source'])}</seg></tuv>'
                f'<tuv xml:lang=\"sv\"><seg>{escaped(item['target'])}</seg></tuv></tu>')
        updated = updated.replace('  </body>', '\n'.join(entries) + '\n  </body>', 1)
        seen.update(x['translation_id'] for x in missing)
    if seen != {x['translation_id'] for x in items}:
        raise RuntimeError(f'Master TM matched {len(seen)} of {len(items)} translations')
    path.write_text(updated, encoding='utf-8')
    ET.parse(path)
    return len(seen)

def update_detailed(path, resource_label):
    tree = ET.parse(path)
    root = tree.getroot()
    body = root.find('body')
    by_id = {tu.get('tuid'): tu for tu in body.findall('tu') if tu.get('tuid')}
    added = updated = 0
    for item in items:
        tid = item['translation_id']
        tu = by_id.get(tid)
        if tu is None:
            tu = ET.SubElement(body, 'tu', {'tuid': tid})
            for k, v in [('project', 'Stellarium'), ('resource', resource_label),
                         ('context', item.get('context') or ''), ('key', item['source'])]:
                prop(tu, k, v)
            for lang in ('en', 'sv'):
                tuv = ET.SubElement(tu, 'tuv')
                tuv.set(XML_LANG, lang)
                ET.SubElement(tuv, 'seg').text = item['source'] if lang == 'en' else item['target']
            added += 1
        else:
            segs = segments(tu)
            if 'en' not in segs or ''.join(segs['en'].itertext()) != item['source']:
                raise RuntimeError(f'Source mismatch in {path.name}: {tid}')
            if 'sv' not in segs:
                raise RuntimeError(f'Missing Swedish segment in {path.name}: {tid}')
            segs['sv'].text = item['target']
            updated += 1
        prop(tu, 'verification-status', 'reviewed-and-read-back')
        prop(tu, 'verified-date', '2026-12-11')
    ET.indent(tree, space='  ')
    tree.write(path, encoding='utf-8', xml_declaration=True)
    ET.parse(path)
    return added, updated

print('updated main TM rows:', update_master())
print('reviewed TMX added/updated:', update_detailed(TM / 'sv-transifex-reviewed.tmx', 'Planetary Features'))
print('dated TMX added/updated:', update_detailed(TM / 'sv-transifex-stellarium-20261211.tmx', 'stellarium-planetary-features (master)'))
