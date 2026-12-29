"""Synchronize a verified, file-qualified live round into local supplements."""
from pathlib import Path
from fluent.syntax import FluentParser, FluentSerializer, ast
import csv, json, sys
root=Path(__file__).resolve().parent
parser,serializer=FluentParser(with_spans=True),FluentSerializer()
def entries(s):
    return {('-' if isinstance(x,ast.Term) else '')+x.id.name:x for x in parser.parse(s).body if isinstance(x,(ast.Message,ast.Term))}
def norm(x):
    import copy
    x=copy.deepcopy(x);x.comment=None
    return serializer.serialize_entry(x).strip()
manifest=json.loads((root/'supplements/manifest.json').read_text())
live=json.load(open('/tmp/luft-babblebird-live.json'))
by_id={(r['file'],r['key']):r for rows in live.values() for r in rows}
rows=list(csv.DictReader(open(sys.argv[1]),delimiter='\t'))
results=[]
for r in rows:
    file,key=r['file'],r['key']
    slugs=[s for s,p in manifest.items() if p.replace('/en/','/{lang}/')==file]
    item=by_id.get((file,key))
    if len(slugs)!=1 or not item or not item['translation'] or item['translation']['state']!='translated':
        results.append((file,key,'skipped identity/state'));continue
    slug=slugs[0];d=root/'supplements'/slug
    en=entries((root/'original/supplements'/slug/'locales/en/messages.ftl').read_text()).get(key)
    src=entries(key+' '+item['body']).get(key)
    target=entries(key+' '+item['translation']['body']).get(key)
    if not en or not src or not target or norm(en)!=norm(src):
        results.append((file,key,'skipped source mismatch'));continue
    adds=entries((d/'additions.ftl').read_text())
    base=entries((d/'baseline.ftl').read_text())
    if key not in adds and key not in base:
        results.append((file,key,'skipped missing baseline'));continue
    dest=d/('additions.ftl' if key in adds else 'corrections.ftl')
    content=dest.read_text() if dest.exists() else ''
    old=entries(content).get(key)
    if old and norm(old)==norm(target):
        results.append((file,key,'already identical'));continue
    value=serializer.serialize_entry(target).rstrip('\n')
    if old:content=content[:old.span.start]+value+content[old.span.end:]
    else:content=content.rstrip()+'\n\n'+value+'\n'
    dest.write_text(content)
    results.append((file,key,'synced'))
with (root/'qa/babblebird'/(Path(sys.argv[1]).stem+'-sync.tsv')).open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['file','key','result']);w.writerows(results)
from collections import Counter
print(Counter(r[2] for r in results))
