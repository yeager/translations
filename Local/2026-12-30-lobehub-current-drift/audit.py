"""Compare the PR's Swedish catalog to current English source namespaces."""
from pathlib import Path
import collections
import csv
import json
import re
import sys
root = Path(__file__).resolve().parent
tree = Path(sys.argv[1]) / 'locales'
def flatten(value, path=()):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from flatten(child, path + (key,))
    elif isinstance(value, str):
        yield '.'.join(path), value
def read(directory, name):
    file = tree / directory / name
    return dict(flatten(json.loads(file.read_text()))) if file.exists() else {}
rows = []
counts = collections.Counter()
pattern = re.compile(r'\{\{[^}]+\}\}|\$\{[^}]+\}|</?[A-Za-z][A-Za-z0-9]*(?:\s[^<>]*)?\s*/?>')
for name in sorted({p.name for directory in ('en-US', 'pr-en-US', 'pr-sv-SE') for p in (tree / directory).glob('*.json')}):
    old = read('pr-en-US', name)
    en = read('en-US', name)
    sv = read('pr-sv-SE', name)
    for key in sorted(old.keys() | en.keys() | sv.keys()):
        if key not in en:
            status = 'removed'
        elif not sv.get(key):
            status = 'missing_swedish'
        elif key in old and old[key] != en[key]:
            status = 'changed_english'
        elif collections.Counter(pattern.findall(en[key])) != collections.Counter(pattern.findall(sv[key])):
            status = 'format_mismatch'
        else:
            counts['matching'] += 1
            continue
        counts[status] += 1
        rows.append([name, key, status, old.get(key), en.get(key), sv.get(key)])
with (root / 'drift.tsv').open('w', newline='') as f:
    writer = csv.writer(f, delimiter='\t')
    writer.writerow(['namespace', 'key', 'status', 'previous_english', 'current_english', 'swedish'])
    writer.writerows(rows)
(root / 'summary.json').write_text(json.dumps(counts, indent=2) + '\n')
print(dict(counts))
