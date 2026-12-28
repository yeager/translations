"""Audit original Luft Swedish catalogs for structural differences and unchanged text."""
from pathlib import Path
from collections import Counter
import json
from fluent.syntax import FluentParser, FluentSerializer, ast

root = Path('/tmp/luft-source')
out = Path(__file__).resolve().parent / 'qa' / 'source-audit'
out.mkdir(parents=True, exist_ok=True)
parser, serializer = FluentParser(), FluentSerializer()
def entries(path):
    body = parser.parse(path.read_text()).body
    return {('-' if isinstance(x, ast.Term) else '') + x.id.name: x for x in body if isinstance(x, (ast.Message, ast.Term))}
def signature(node):
    c = Counter()
    def walk(x):
        if isinstance(x, ast.VariableReference): c['variable:' + x.id.name] += 1
        if isinstance(x, ast.TermReference): c['term:' + x.id.name] += 1
        if isinstance(x, ast.SelectExpression):
            for v in x.variants: c['variant:' + (v.key.name if isinstance(v.key, ast.Identifier) else v.key.value)] += 1
        if isinstance(x, ast.BaseNode):
            for k, v in vars(x).items():
                if k != 'span': walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    walk(node)
    return c
rows = []
total = 0
for en in sorted(root.rglob('locales/en/*.ftl')):
    sv = Path(str(en).replace('/en/', '/sv/'))
    a, b = entries(en), entries(sv) if sv.exists() else {}
    total += len(a)
    for k in sorted(a):
        if k not in b:
            rows.append([str(en.relative_to(root)), k, 'missing'])
            continue
        x, y = a[k], b[k]
        if signature(x) != signature(y) or [v.id.name for v in x.attributes] != [v.id.name for v in y.attributes]:
            rows.append([str(en.relative_to(root)), k, 'signature-or-attribute'])
        x.comment = y.comment = None
        if serializer.serialize_entry(x) == serializer.serialize_entry(y):
            rows.append([str(en.relative_to(root)), k, 'identical'])
(out / 'findings.tsv').write_text('file\tkey\ttype\n' + ''.join('\t'.join(r) + '\n' for r in rows))
summary = {'source_entries': total, 'findings': dict(Counter(r[2] for r in rows)),
           'note': 'Identical text may be correct Swedish, names, key labels or placeholders. Findings refer to upstream baseline.'}
(out / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps(summary))
