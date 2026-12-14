import json
from pathlib import Path
import xml.etree.ElementTree as ET

HERE = Path(__file__).parent
review = json.loads((HERE / 'android-notes-reviewed.json').read_text())
root = ET.Element('tmx', {'version': '1.4'})
ET.SubElement(root, 'header', {
    'creationtool': 'Nextcloud Transifex Swedish review',
    'creationtoolversion': '2026-12-14',
    'segtype': 'sentence',
    'o-tmf': 'unknown',
    'adminlang': 'en',
    'srclang': 'en',
    'datatype': 'PlainText',
})
body = ET.SubElement(root, 'body')
xml_lang = '{http://www.w3.org/XML/1998/namespace}lang'
expected = set()
for row in review['rows']:
    for form, source in row['source'].items():
        target = row['target_after'][form]
        expected.add((source, target))
        tu = ET.SubElement(body, 'tu', {'tuid': f"{row['translation_id']}:{form}"})
        for kind, value in [
            ('x-project', review['project']),
            ('x-resource', review['resource']),
            ('x-review-date', review['date']),
            ('x-reviewed', 'true'),
            ('x-review-decision', row['decision']),
            ('x-review-reason', row['review_reason']),
            ('x-plural-form', form),
            ('x-key', str(row.get('key') or '')),
            ('x-context', str(row.get('context') or '')),
            ('x-occurrences', str(row.get('occurrences') or '')),
        ]:
            ET.SubElement(tu, 'prop', {'type': kind}).text = value
        for lang, text in [('en', source), ('sv', target)]:
            tuv = ET.SubElement(tu, 'tuv', {xml_lang: lang})
            ET.SubElement(tuv, 'seg').text = text
ET.indent(root, space='  ')
out = HERE / 'android-notes-reviewed.tmx'
ET.ElementTree(root).write(out, encoding='utf-8', xml_declaration=True)
check = ET.parse(out).getroot()
actual = set()
for tu in check.findall('./body/tu'):
    pair = {v.get(xml_lang): v.find('seg').text or '' for v in tu.findall('tuv')}
    if set(pair) != {'en', 'sv'}:
        raise SystemExit('TMX language pair mismatch')
    actual.add((pair['en'], pair['sv']))
if len(check.findall('./body/tu')) != sum(len(row['source']) for row in review['rows']) or actual != expected:
    raise SystemExit('TMX does not exactly match the reviewed translations')
print({'tmx_units': len(check.findall('./body/tu')), 'distinct_pairs': len(actual), 'path': str(out)})
