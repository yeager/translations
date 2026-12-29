from pathlib import Path
import collections
import json
import re
import sys

root = Path(__file__).resolve().parents[1]
qa = root / 'qa'
source = json.loads((root / 'upstream/web/src/assets/locales/en.json').read_text())
target = json.loads((root / 'sv.json').read_text())

def flatten(node, path=()):
    if isinstance(node, dict):
        for key, value in node.items():
            yield from flatten(value, path + (key,))
    elif isinstance(node, str):
        yield '.'.join(path), node
    else:
        raise ValueError(f'Unexpected value at {path}')

a, b = dict(flatten(source)), dict(flatten(target))
pattern = re.compile(r'\{[\w.:-]+\}')
issues = []
for key in a.keys() | b.keys():
    if key not in a or key not in b:
        issues.append([key, 'key mismatch'])
    elif not b[key] or collections.Counter(pattern.findall(a[key])) != collections.Counter(pattern.findall(b[key])):
        issues.append([key, 'empty or placeholder mismatch'])
(qa / 'placeholders.json').write_text(json.dumps({'entries': len(a), 'issues': issues}, ensure_ascii=False, indent=2) + '\n')
(qa / 'sv.txt').write_text('\n'.join(b.values()) + '\n')
for name, data in [('en', a), ('sv', b)]:
    (qa / f'lint-{name}.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
q = lambda value: json.dumps(value, ensure_ascii=False)
header = 'msgid ""\nmsgstr ""\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Language: sv\\n"\n\n'
(qa / 'catalog.po').write_text(header + '\n\n'.join(
    'msgctxt ' + q(key) + '\nmsgid ' + q(value) + '\nmsgstr ' + q(b.get(key, ''))
    for key, value in a.items()) + '\n')
print(f'{len(a)} entries, {len(issues)} issues')
sys.exit(bool(issues))
