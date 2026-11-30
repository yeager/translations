import json, pathlib, re
import polib
from lxml import etree
D = pathlib.Path(__file__).parent
po = polib.pofile(str(D / 'reviewed.sv.po'))
old = polib.pofile(str(D / 'latest.sv.po'))
active = [m for m in po if m.msgid and not m.obsolete]
oldmap = {(m.msgctxt, m.msgid): m.msgstr for m in old}
changed = sum(oldmap.get((m.msgctxt, m.msgid)) != m.msgstr for m in active if m.msgid != 'translator-credits')
tag_re = re.compile(r'<(/?)([A-Za-z_:][\w:.-]*)(\s[^<>]*?)?\s*/?>')
attr_re = re.compile(r'([\w:-]+)="([^"]*)"')
errors = []
text = []
for m in active:
    if m.msgctxt == '_' or m.msgid == 'translator-credits':
        continue
    a, b = tag_re.findall(m.msgid), tag_re.findall(m.msgstr)
    if [x[1] for x in a] != [x[1] for x in b]:
        errors.append((m.msgid, 'tag sequence'))
    attrs = lambda tags: [(k, v) for _, _, s in tags for k, v in attr_re.findall(s or '')]
    if attrs(a) != attrs(b):
        errors.append((m.msgid, 'markup attributes'))
    if re.findall(r'%(?:\d+\$)?[A-Za-z%]', m.msgid) != re.findall(r'%(?:\d+\$)?[A-Za-z%]', m.msgstr):
        errors.append((m.msgid, 'format placeholders'))
    try:
        safe_markup = re.sub(r'<(/?)_:', r'<\1', m.msgstr)
        root = etree.fromstring(('<root>' + safe_markup + '</root>').encode())
        text.append(' '.join(root.itertext()))
    except Exception as e:
        errors.append((m.msgid, 'unparseable markup: ' + str(e)))
for f in (D / 'upstream/help/C').glob('*.page'):
    etree.parse(str(f))
(D / 'hunspell-input.txt').write_text('\n'.join(text), encoding='utf-8')
report = json.load(open(D / 'lint.json'))
print(f"active={len(active)} translated={sum(bool(m.msgstr) for m in active)} fuzzy={sum('fuzzy' in m.flags for m in active)} empty={sum(not m.msgstr for m in active)} corrected={changed}")
print(f"markup/placeholder/xml errors={len(errors)} l10n-lint errors={report['errors']} warnings={report['warnings']}")
if errors:
    print(errors)
    raise SystemExit(1)
