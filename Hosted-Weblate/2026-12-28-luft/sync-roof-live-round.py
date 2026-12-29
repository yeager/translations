"""Synchronize verified Roof translations with the local reviewed catalog."""
from pathlib import Path
from fluent.syntax import FluentParser, FluentSerializer, ast
import csv, sys
root = Path(__file__).resolve().parent
roof = root / 'linked-roof'
parser, serializer = FluentParser(with_spans=True), FluentSerializer()
def entries(text):
    return {entry.id.name: entry for entry in parser.parse(text).body if isinstance(entry, ast.Message)}
def normalized(entry):
    from copy import deepcopy
    entry = deepcopy(entry)
    entry.comment = None
    return serializer.serialize_entry(entry).strip()
rows = list(csv.DictReader(open(sys.argv[1]), delimiter='\t'))
results = []
for row in rows:
    file, key = row['file'], row['key']
    name = Path(file).name
    if file != 'locales/{lang}/' + name or row['state'] != 'translated' or not (roof / 'source/en' / name).exists():
        results.append((file, key, 'skipped identity/state'))
        continue
    source = entries((roof / 'source/en' / name).read_text()).get(key)
    live_source = entries(key + ' ' + row['english']).get(key)
    target = entries(key + ' ' + row['swedish']).get(key)
    if not source or not live_source or not target or normalized(source) != normalized(live_source):
        results.append((file, key, 'skipped source mismatch'))
        continue
    existing = entries((roof / 'source/sv' / name).read_text())
    destination = roof / ('corrections' if key in existing else 'suggested') / name
    text = destination.read_text() if destination.exists() else ''
    old = entries(text).get(key)
    value = normalized(target)
    if old and normalized(old) == value:
        results.append((file, key, 'already identical'))
        continue
    if old:
        text = text[:old.span.start] + value + text[old.span.end:]
    else:
        text = text.rstrip() + '\n\n' + value + '\n'
    destination.write_text(text)
    results.append((file, key, 'synced'))
with (root / 'qa/babblebird' / (Path(sys.argv[1]).stem + '-roof-sync.tsv')).open('w', newline='') as stream:
    writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
    writer.writerow(['file', 'key', 'result'])
    writer.writerows(results)
from collections import Counter
print(Counter(result for _, _, result in results))
