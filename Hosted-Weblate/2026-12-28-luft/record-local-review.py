"""Record source and reviewed target for an explicitly reviewed Babblebird area."""
from pathlib import Path
from collections import Counter
from copy import deepcopy
from fluent.syntax import FluentParser, FluentSerializer, ast
import csv, json, sys

root = Path(__file__).resolve().parent
parser, serializer = FluentParser(), FluentSerializer()
def entries(text):
    return {('-' if isinstance(entry, ast.Term) else '') + entry.id.name: entry for entry in parser.parse(text).body if isinstance(entry, (ast.Message, ast.Term))}
def normalized(entry):
    if entry is None:
        return ''
    entry = deepcopy(entry)
    entry.comment = None
    return serializer.serialize_entry(entry).strip()

area, output = sys.argv[1:]
snapshot = json.loads(Path('/tmp/luft-babblebird-live.json').read_text())[area]
manifest = json.loads((root / 'supplements/manifest.json').read_text())
catalogs = {}
for slug, path in manifest.items():
    file = path.replace('/en/', '/{lang}/')
    catalogs[file] = (
        entries((root / f'original/supplements/{slug}/locales/en/messages.ftl').read_text()),
        entries((root / f'reviewed/supplements/{slug}/locales/sv/messages.ftl').read_text()),
    )
for source in (root / 'linked-roof/source/en').glob('*.ftl'):
    catalogs['locales/{lang}/' + source.name] = (
        entries(source.read_text()), entries((root / 'linked-roof/reviewed/sv' / source.name).read_text())
    )
rows = []
for row in snapshot:
    if row['translation']:
        continue
    key, file = row['key'], row['file']
    en, sv = catalogs.get(file, ({}, {}))
    live = entries(key + ' ' + row['body']).get(key)
    source, target = en.get(key), sv.get(key)
    status = 'source matches' if source and live and normalized(source) == normalized(live) else 'source mismatch'
    if not target:
        status = 'target missing'
    rows.append([file, key, normalized(live), normalized(target), status])
with Path(output).open('w', newline='') as stream:
    writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
    writer.writerow(['file', 'key', 'english', 'local_swedish', 'source_check'])
    writer.writerows([[value.replace('\n', r'\n') for value in row] for row in rows])
print(area, len(rows), dict(Counter(row[-1] for row in rows)))
