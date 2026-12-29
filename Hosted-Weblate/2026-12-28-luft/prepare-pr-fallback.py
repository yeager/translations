"""Prepare missing Swedish messages on a checkout of the existing Babblebird PR."""
from pathlib import Path
from fluent.syntax import FluentParser, FluentSerializer, ast
import argparse, csv, json
p=argparse.ArgumentParser()
p.add_argument('checkout',type=Path)
args=p.parse_args()
root=Path(__file__).resolve().parent
parser=FluentParser()
serializer=FluentSerializer()
def parse(path):
    if not path.exists(): return '', {}
    text=path.read_text()
    nodes=parser.parse(text).body
    return text,{('-' if isinstance(n,ast.Term) else '')+n.id.name:n for n in nodes if isinstance(n,(ast.Message,ast.Term))}
def canon(n):
    n.comment=None
    return serializer.serialize_entry(n).strip()
def raw(text,n):
    start=n.span.start
    if n.comment: start=n.id.span.start-1 if isinstance(n,ast.Term) else n.id.span.start
    return text[start:n.span.end]
records=[]
snapshot=Path('/tmp/luft-babblebird-current.json')
live={}
if snapshot.exists():
    for rows in json.loads(snapshot.read_text()).values():
        for row in rows:
            live[(row['file'],row['key'])]=row['translation']
def normalize(n):
    if isinstance(n,ast.SelectExpression):
        exact=next((v for v in n.variants if isinstance(v.key,ast.NumberLiteral) and v.key.value=='1'),None)
        one=next((v for v in n.variants if isinstance(v.key,ast.Identifier) and v.key.name=='one'),None)
        if exact and one and exact.value.equals(one.value): n.variants.remove(one)
    if isinstance(n,ast.BaseNode):
        for k,v in vars(n).items():
            if k!='span': normalize(v)
    elif isinstance(n,list):
        for v in n: normalize(v)
for slug,enpath in json.loads((root/'supplements/manifest.json').read_text()).items():
    enroot=root/'original/supplements'/slug/'locales/en/messages.ftl'
    svroot=root/'reviewed/supplements'/slug/'locales/sv/messages.ftl'
    _,original=parse(enroot)
    svtext,desired=parse(svroot)
    _,current_en=parse(args.checkout/enpath)
    svpath=args.checkout/enpath.replace('/en/','/sv/')
    current_text,current=parse(svpath)
    additions=[]
    for key,n in desired.items():
        if key not in original or key not in current_en or canon(original[key])!=canon(current_en[key]):
            records.append([slug,key,'source-changed']);continue
        desired_text=raw(svtext,n)
        if key in current:
            records.append([slug,key,'same' if canon(current[key])==canon(n) else 'existing-different'])
            continue
        translated=live.get((enpath.replace('/en/','/{lang}/'),key))
        if translated:
            live_node=parser.parse_entry(key+' '+translated['body'])
            if isinstance(live_node,(ast.Message,ast.Term)):
                normalize(live_node)
                normalize(n)
                if canon(live_node)!=canon(n):
                    records.append([slug,key,'live-different'])
                    continue
        additions.append(desired_text)
        records.append([slug,key,'add'])
    if additions:
        svpath.parent.mkdir(parents=True,exist_ok=True)
        svpath.write_text(current_text.rstrip()+'\n\n'+'\n\n'.join(additions)+'\n')
out=root/'qa/pr-fallback.tsv'
with out.open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['area','key','action']);w.writerows(records)
from collections import Counter
print(dict(Counter(r[2] for r in records)))
