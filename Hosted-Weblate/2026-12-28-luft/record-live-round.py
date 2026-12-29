"""Record newly translated public Babblebird entries between two inventory snapshots."""
import csv, json, sys
from pathlib import Path
from fluent.syntax import FluentParser, ast

before_path, after_path, area, output = sys.argv[1:]
before = json.loads(Path(before_path).read_text())
after = json.loads(Path(after_path).read_text())
old = {(row['file'], row['key']): row for row in before[area]}
rows = []
for row in after[area]:
    previous = old.get((row['file'], row['key']))
    translation = row.get('translation')
    if not previous or previous['body'] != row['body'] or previous.get('translation') or not translation or translation['state'] != 'translated':
        continue
    parsed = FluentParser().parse(row['key'] + ' ' + translation['body'])
    if any(isinstance(entry, ast.Junk) for entry in parsed.body):
        raise ValueError(f"Invalid Fluent: {row['file']} {row['key']}")
    rows.append([row['file'], row['key'], row['body'], translation['body'], translation['state']])
with Path(output).open('w', newline='') as stream:
    writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
    writer.writerow(['file', 'key', 'english', 'swedish', 'state'])
    writer.writerows(rows)
print(f'{area}: {len(rows)} verified new translations')
