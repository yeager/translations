"""Compare a Babblebird public snapshot with the reviewed Fluent catalogs."""
from pathlib import Path
import csv, json, sys
from fluent.syntax import FluentParser, FluentSerializer, ast

root = Path(__file__).resolve().parent
area, snapshot = sys.argv[1:3]
live = json.loads(Path(snapshot).read_text())[area]
manifest = json.loads((root / 'supplements/manifest.json').read_text())
inverse = {path.replace('/en/', '/{lang}/'): slug for slug, path in manifest.items()}
parser, serializer = FluentParser(), FluentSerializer()

def normalize(node):
    if isinstance(node, ast.SelectExpression):
        exact = next((v for v in node.variants if isinstance(v.key, ast.NumberLiteral) and v.key.value == '1'), None)
        one = next((v for v in node.variants if isinstance(v.key, ast.Identifier) and v.key.name == 'one'), None)
        # Babblebird adds the Swedish one category beside an exact numeric 1.
        if exact and one and exact.value.equals(one.value):
            node.variants.remove(one)
    if isinstance(node, ast.BaseNode):
        for key, value in vars(node).items():
            if key != 'span':
                normalize(value)
    elif isinstance(node, list):
        for value in node:
            normalize(value)

def canonical(node):
    node.comment = None
    normalize(node)
    return serializer.serialize_entry(node).strip()

def catalog(path):
    return {('-' if isinstance(node, ast.Term) else '') + node.id.name: canonical(node)
            for node in parser.parse(path.read_text()).body
            if isinstance(node, (ast.Message, ast.Term))}

def body(key, text):
    node = parser.parse_entry(key + ' ' + text)
    return canonical(node) if isinstance(node, (ast.Message, ast.Term)) else None

cache, verified, differences = {}, [], []
for row in live:
    slug = inverse.get(row['file'])
    if not slug:
        differences.append((row['key'], 'unmapped'))
        continue
    if slug not in cache:
        cache[slug] = tuple(catalog(root / loc / 'supplements' / slug / 'locales' / lang / 'messages.ftl')
                            for loc, lang in [('original', 'en'), ('reviewed', 'sv')])
    en, sv = cache[slug]
    key, translation = row['key'], row['translation']
    if not translation:
        differences.append((key, 'missing'))
    elif en.get(key) != body(key, row['body']) or sv.get(key) != body(key, translation['body']):
        differences.append((key, 'different'))
    else:
        verified.append([row['file'], key, row['body'], translation['body'], translation['state']])

with (root / 'qa' / f'{area}-live-verified.tsv').open('w', newline='') as f:
    writer = csv.writer(f, delimiter='\t', lineterminator='\n')
    writer.writerow(['file', 'key', 'english', 'swedish', 'state'])
    writer.writerows(verified)
print(f'{area}: {len(verified)}/{len(live)} match, {len(differences)} missing or different')
if differences:
    print(differences[:12])
