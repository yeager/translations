"""Sync explicitly reviewed Babblebird transitions to pinned local supplements."""
from pathlib import Path
from fluent.syntax import FluentParser, FluentSerializer, ast
import csv, json
root = Path(__file__).resolve().parent
parser, serializer = FluentParser(with_spans=True), FluentSerializer()
def entries(s):
    return {('-' if isinstance(x, ast.Term) else '') + x.id.name:x for x in parser.parse(s).body if isinstance(x,(ast.Message,ast.Term))}
manifest = json.loads((root/'supplements/manifest.json').read_text())
live = json.load(open('/tmp/luft-babblebird-live.json'))
by_id = {(a,r['file'],r['key']):r for a,rows in live.items() for r in rows}
log = []
for r in csv.DictReader((root/'qa/babblebird/review-transitions.tsv').open(),delimiter='\t'):
    file,key = r['file'],r['key']
    matches = [slug for slug,path in manifest.items() if path.replace('/en/','/{lang}/')==file]
    item = by_id.get((r['area'],file,key))
    if len(matches)!=1 or not item or not item['translation'] or item['translation']['state']!='translated':
        log.append((file,key,'skipped identity or state'));continue
    slug = matches[0]
    en = entries((root/'original/supplements'/slug/'locales/en/messages.ftl').read_text()).get(key)
    src = entries(key+' '+item['body']).get(key)
    if en: en.comment = None
    if src: src.comment = None
    if not en or not src or serializer.serialize_entry(en).strip()!=serializer.serialize_entry(src).strip():
        log.append((file,key,'skipped source mismatch'));continue
    target = entries(key+' '+item['translation']['body']).get(key)
    if not target:
        log.append((file,key,'skipped invalid translation'));continue
    d = root/'supplements'/slug
    additions = entries((d/'additions.ftl').read_text())
    baseline = entries((d/'baseline.ftl').read_text())
    dest = d/('additions.ftl' if key in additions else 'corrections.ftl')
    if key not in additions and key not in baseline:
        log.append((file,key,'skipped missing baseline'));continue
    content = dest.read_text() if dest.exists() else ''
    old = entries(content).get(key)
    value = serializer.serialize_entry(target).rstrip('\n')
    if old:
        content = content[:old.span.start]+value+content[old.span.end:]
    else:
        content = content.rstrip()+'\n\n'+value+'\n'
    dest.write_text(content)
    log.append((file,key,'synced'))
with (root/'qa/babblebird/local-sync.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(('file','key','result'));w.writerows(log)
from collections import Counter
print(Counter(x[2] for x in log))
