"""Synchronize explicitly reviewed live values from verified TSV exports."""
from pathlib import Path
from copy import deepcopy
import csv, sys
from fluent.syntax import FluentParser, FluentSerializer, ast

root = Path(__file__).resolve().parent
parser, serializer = FluentParser(with_spans=True), FluentSerializer()
slug, export, *keys = sys.argv[1:]
with (root / export).open() as f:
    live = {r['key']: r for r in csv.DictReader(f, delimiter='\t')}
pending = set(keys)
for path in (root / 'supplements' / slug).glob('*.ftl'):
    text = path.read_text()
    edits = []
    for old in parser.parse(text).body:
        if not isinstance(old, ast.Message) or old.id.name not in pending:
            continue
        key = old.id.name
        row = live[key]
        assert row['state'] == 'translated', (key, row['state'])
        body = row['live_body'].replace(r'\n', '\n')
        new = next(x for x in parser.parse(key + ' ' + body).body if isinstance(x, ast.Message))
        replacement = serializer.serialize_entry(new).rstrip('\n')
        edits.append((old.span.start, old.span.end, replacement))
        pending.remove(key)
    for start, end, value in reversed(edits):
        text = text[:start] + value + text[end:]
    if edits:
        path.write_text(text)
assert not pending, pending
print('Synced', len(keys), 'reviewed values')
