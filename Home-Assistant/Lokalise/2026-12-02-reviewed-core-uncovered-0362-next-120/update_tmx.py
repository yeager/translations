import hashlib, html, json, re
import xml.etree.ElementTree as ET
from pathlib import Path

D = Path(__file__).parent
manifest = json.loads((D / 'tmx-import-manifest.json').read_text())
report = 'https://github.com/yeager/translations/tree/main/Home-Assistant/Lokalise/2026-12-02-reviewed-core-uncovered-0362-next-120'
root = Path('/home/yeager/Dokument/ChatGPT/l10n')
targets = [
    root / '.swedish-tm-main-20261201b/sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx',
    root / '.translations-main-20261201/Home-Assistant/sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx',
]

def props(values):
    return ''.join(f'<prop type="{name}">{html.escape(str(value), quote=False)}</prop>' for name, value in values.items())

def unit(row):
    metadata = {
        'source': row['key'],
        'review-report': report,
        'core-source-key': row['key'],
        'lokalise-key-id': row['key_id'],
        'lokalise-translation-id': row['translation_id'],
        'lokalise-project-id': '130246255a974bd3b5e8a1.51616605',
        'verification-method': 'Lokalise live API read; current Core source/context/reference review; placeholders checked',
        'status': row['status'],
        'verified-date': manifest['verified_date'],
        'source-revision': manifest['source_revision'],
        'review-history': row['review-history'],
    }
    return (f'<tu tuid="lokalise:{row["translation_id"]}">{props(metadata)}'
            f'<tuv xml:lang="en"><seg>{html.escape(row["en"], quote=False)}</seg></tuv>'
            f'<tuv xml:lang="sv"><seg>{html.escape(row["sv"], quote=False)}</seg></tuv></tu>')

keys = {x['key'] for x in manifest['units']}
ids = {f"lokalise:{x['translation_id']}" for x in manifest['units']}
pattern = re.compile(r'<tu\b.*?</tu>', re.S)
for path in targets:
    text = path.read_text(encoding='utf-8')
    output, cursor, removed = [], 0, 0
    for match in pattern.finditer(text):
        block = match.group(0)
        tuid_match = re.search(r'<tu\b[^>]*\btuid="([^"]+)"', block)
        tuid = tuid_match.group(1) if tuid_match else ''
        key_match = re.search(r'<prop type="(?:core-source-key|source-key|lokalise-key)">(.*?)</prop>', block, re.S)
        key = html.unescape(key_match.group(1)) if key_match else tuid
        output.append(text[cursor:match.start()])
        if tuid in ids or key in keys:
            removed += 1
        else:
            output.append(block)
        cursor = match.end()
    output.append(text[cursor:])
    cleaned = ''.join(output)
    assert '</body>' in cleaned
    additions = '\n    ' + '\n    '.join(unit(x) for x in manifest['units']) + '\n'
    cleaned = cleaned.replace('</body>', additions + '</body>', 1)
    path.write_text(cleaned, encoding='utf-8')
    parsed = ET.parse(path)
    seen = {}
    for tu in parsed.getroot().iter('tu'):
        pp = {x.get('type'):x.text or '' for x in tu.findall('prop')}
        key = pp.get('core-source-key')
        if key in keys:
            assert key not in seen, f'duplicate TMX unit for {key}'
            seen[key] = tu
    assert set(seen) == keys, (path, len(seen), len(keys))
    for row in manifest['units']:
        tu = seen[row['key']]
        vals = {t.get('{http://www.w3.org/XML/1998/namespace}lang'):''.join(s.text or '' for s in t.findall('seg')) for t in tu.findall('tuv')}
        assert vals == {'en':row['en'],'sv':row['sv']}, (row['key'], vals)
    print(path.name, 'removed', removed, 'added', len(manifest['units']), 'tu-count', sum(1 for _ in parsed.getroot().iter('tu')), 'sha256', hashlib.sha256(path.read_bytes()).hexdigest())
