import html, json, re
import xml.etree.ElementTree as ET
from pathlib import Path

P = Path(__file__).parent
T = Path('/home/yeager/.codex/worktrees/0ad-review/swedish-tm/sv-transifex-audacity-transifex.tmx')
batch = json.loads((P / 'reviewed-rows-049.json').read_text())
readback = json.loads((P / 'review-batch-049-readback.json').read_text())
assert readback['confirmed'] == 50 and readback['total'] == 50 and not readback['remaining_differences']
text = T.read_text()
assert text.count('</body>') == 1 and text.startswith('<?xml')

def e(s): return html.escape(s, quote=False)
def unit(x):
    rid = x['resource_string_id']
    tid = x['translation_id']
    props = [
        ('project', 'Transifex:Audacity'),
        ('resource', 'audacity4'),
        ('context', x['context'] or ''),
        ('source-string-id', rid),
        ('verification-status', 'reviewed-and-read-back'),
        ('verified-date', '2026-12-17'),
    ]
    # Keep the singular plural form accessible alongside TMX's default segment.
    if 'one' in x['target'] and 'other' in x['target']:
        props.append(('target-one', x['target']['one']))
    body = ''.join(f'<prop type="{e(k)}">{e(v)}</prop>' for k, v in props)
    source = x['source'].get('other', x['source'].get('one', ''))
    target = x['target'].get('other', x['target'].get('one', ''))
    return f'<tu tuid="{e(tid)}">{body}<tuv xml:lang="en"><seg>{e(source)}</seg></tuv><tuv xml:lang="sv"><seg>{e(target)}</seg></tuv></tu>'

updated = 0
added = 0
for x in batch:
    oldid = x['translation_id']
    pattern = re.compile(r'<tu tuid="' + re.escape(oldid) + r'">.*?</tu>', re.DOTALL)
    replacement = unit(x)
    text, n = pattern.subn(lambda _: replacement, text, count=1)
    if n: updated += 1
    else:
        body_end = text.index('</body>')
        text = text[:body_end] + replacement + text[body_end:]
        added += 1
T.write_text(text)
root = ET.parse(T).getroot()
tus = root.findall('.//tu')
by_source_id = {}
for tu in tus:
    for prop in tu.findall('prop'):
        if prop.get('type') == 'source-string-id': by_source_id[prop.text] = tu
assert len(tus) >= len(batch)
for x in batch:
    tu = by_source_id.get(x['resource_string_id'])
    assert tu is not None, x['resource_string_id']
    prop = {p.get('type'): p.text for p in tu.findall('prop')}
    target = tu.find("tuv[@{http://www.w3.org/XML/1998/namespace}lang='sv']/seg")
    assert prop.get('verification-status') == 'reviewed-and-read-back'
    assert prop.get('context') == x['context']
    assert ''.join(target.itertext()) == x['target'].get('other', x['target'].get('one', ''))
    if 'one' in x['target'] and 'other' in x['target']:
        assert prop.get('target-one') == x['target']['one']
print(json.dumps({'updated': updated, 'added': added, 'verified_units': len(batch), 'total_units': len(tus), 'plural_forms_preserved': sum('one' in x['target'] and 'other' in x['target'] for x in batch)}))
