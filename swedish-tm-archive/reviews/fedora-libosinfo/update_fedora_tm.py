"""Import reviewed libosinfo project strings into the Fedora TM."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from html import escape
from pathlib import Path
import re
import subprocess
import polib
import sys
import xml.etree.ElementTree as ET

root = Path(__file__).parent
repo = root.parents[1]
tm_path = repo / 'sv-fedora.po'
tm = polib.pofile(str(tm_path), encoding='utf-8')
by_key = {(e.msgctxt, e.msgid): e for e in tm if e.msgid and not e.obsolete}
incoming = defaultdict(list)
for project in ['libosinfo', 'osinfo-db', 'osinfo-db-tools']:
    po = polib.pofile(str(root / f'{project}.sv.po'), encoding='utf-8')
    for e in po:
        if e.msgid and e.msgstr and not e.fuzzy and e.msgstr != e.msgid:
            incoming[e.msgid].append((project, e.msgstr))

# These earlier TM entries have clear errors in this project's CLI wording.
replace_global = {
    'Unable to create RNG parser for %s',
    'Unable to parse RNG %s',
    'Unable to create RNG validation context %s',
    'The required width (in pixels) of the avatar',
    'The required height (in pixels) of the avatar.',
    'Missing product upgrades id property',
    'Expected configuration key=value',
}
added = updated = scoped = skipped = 0
for source, rows in incoming.items():
    targets = {target for _, target in rows}
    existing = by_key.get((None, source))
    if len(targets) > 1:
        for project, target in rows:
            context = f'Fedora:{project}'
            item = by_key.get((context, source))
            if item:
                if item.msgstr != target:
                    item.msgstr = target
                    updated += 1
            else:
                item = polib.POEntry(msgctxt=context, msgid=source, msgstr=target,
                                     comment='Reviewed Swedish translation; project-scoped.')
                tm.append(item); by_key[(context, source)] = item; added += 1
            scoped += 1
        continue
    target = next(iter(targets))
    if existing and existing.msgstr != target:
        if source in replace_global:
            existing.msgstr = target
            existing.comment = 'Reviewed correction from Fedora libosinfo project.'
            updated += 1
        else:
            project = rows[0][0]
            context = f'Fedora:{project}'
            item = by_key.get((context, source))
            if item:
                if item.msgstr != target:
                    item.msgstr = target
                    updated += 1
            else:
                item = polib.POEntry(msgctxt=context, msgid=source, msgstr=target,
                                     comment='Reviewed Swedish translation; project-scoped.')
                tm.append(item); by_key[(context, source)] = item; added += 1
            scoped += 1
    elif existing:
        skipped += 1
    else:
        item = polib.POEntry(msgid=source, msgstr=target,
                             comment='from yeager:fedora-libosinfo-review')
        tm.append(item); by_key[(None, source)] = item; added += 1

tm.save(str(tm_path))
sys.path.insert(0, str(repo / 'scripts'))
import import_reviewed
# Preserve historical source/project metadata in existing TMX units, remove
# replaced pairs, and append only genuinely new reviewed pairs.
raw = subprocess.check_output(['git', 'show', 'HEAD:sv-fedora.tmx'], cwd=repo, text=True)
current = polib.pofile(str(tm_path), encoding='utf-8')
remaining = Counter((e.msgid, e.msgstr) for e in current
                    if e.msgid and e.msgstr and not e.obsolete and not e.fuzzy and not e.msgid_plural)
tu_re = re.compile(r'    <tu>\n.*?    </tu>', re.S)
preserved = []
for match in tu_re.finditer(raw):
    block = match.group(0)
    element = ET.fromstring(block)
    variants = {node.get('{http://www.w3.org/XML/1998/namespace}lang'): ''.join(node.find('seg').itertext())
                for node in element.findall('tuv')}
    pair = (variants.get('en', ''), variants.get('sv', ''))
    if remaining[pair] > 0:
        preserved.append(block)
        remaining[pair] -= 1
new_units = []
for (source, target), count in sorted(remaining.items()):
    if count <= 0:
        continue
    contexts = {e.msgctxt for e in current
                if e.msgid == source and e.msgstr == target and e.msgctxt and not e.obsolete and not e.fuzzy}
    context_prop = f'      <prop type="context">{escape(sorted(contexts)[0])}</prop>\n' if contexts else ''
    for _ in range(count):
        new_units.append('    <tu>\n'
                         '      <prop type="project">yeager:fedora</prop>\n'
                         f'{context_prop}'
                         f'      <tuv xml:lang="en"><seg>{import_reviewed.esc(source)}</seg></tuv>\n'
                         f'      <tuv xml:lang="sv"><seg>{import_reviewed.esc(target)}</seg></tuv>\n'
                         '    </tu>')
date = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
raw = re.sub(r'creationdate="[^"]+"', f'creationdate="{date}"', raw, count=1)
body_start = raw.index('  <body>') + len('  <body>')
body_end = raw.index('</body>', body_start)
body = '\n' + '\n'.join(preserved + new_units) + '\n  '
tmx = raw[:body_start] + body + raw[body_end:]
(repo / 'sv-fedora.tmx').write_text(tmx, encoding='utf-8')
print(f'Fedora TM: added={added}, updated={updated}, scoped={scoped}, unchanged-existing={skipped}, reviewed-sources={len(incoming)}')
