"""Generate review inputs from the patched Dawarich checkout."""
import collections
import json
from pathlib import Path
import sys
import yaml
import polib

root = Path(__file__).resolve().parent
locales = Path(sys.argv[1]) / 'config/locales'
def leaves(value, path=()):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from leaves(child, path + (str(key),))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from leaves(child, path + (str(index),))
    elif isinstance(value, str):
        yield '.'.join(path), value

en, sv = {}, {}
for file in sorted(locales.glob('*.en.yml')) + [locales / 'en.yml']:
    name = 'sv.yml' if file.name == 'en.yml' else file.name.replace('.en.', '.sv.')
    a = dict(leaves(yaml.safe_load(file.read_text())['en']))
    b = dict(leaves(yaml.safe_load((locales / name).read_text())['sv']))
    assert a.keys() == b.keys(), name
    for key in a:
        context = name + ':' + key
        en[context], sv[context] = a[key], b[key]

for lang, data in [('en', en), ('sv', sv)]:
    (root / ('lint-' + lang + '.json')).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
catalog = polib.POFile()
catalog.metadata = {'Content-Type': 'text/plain; charset=UTF-8', 'Language': 'sv',
                    'Project-Id-Version': 'Dawarich', 'PO-Revision-Date': '2026-12-30 00:00+0000',
                    'Last-Translator': 'Local review', 'Language-Team': 'Swedish',
                    'MIME-Version': '1.0', 'Content-Transfer-Encoding': '8bit'}
for key in en:
    if en[key]:
        catalog.append(polib.POEntry(msgctxt=key, msgid=en[key], msgstr=sv[key]))
catalog.save(str(root / 'catalog.po'))
(root / 'text.txt').write_text('\n'.join(sv.values()))
print('Generated', len(en), 'pairs')
