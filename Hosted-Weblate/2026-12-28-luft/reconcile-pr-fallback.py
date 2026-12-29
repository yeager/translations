"""Reapply the reviewed PR delta by Fluent key onto a newer Babblebird branch."""
from pathlib import Path
from fluent.syntax import FluentParser,FluentSerializer,ast
import argparse,subprocess,csv,json
p=argparse.ArgumentParser()
p.add_argument('old_checkout',type=Path)
p.add_argument('new_checkout',type=Path)
p.add_argument('--base',required=True)
args=p.parse_args()
root=Path(__file__).resolve().parent
parser=FluentParser();serializer=FluentSerializer()
def git(*a):
    return subprocess.check_output(['git','-C',str(args.old_checkout),*a])
def entries(text):
    nodes=parser.parse(text).body
    assert not any(isinstance(n,ast.Junk) for n in nodes)
    return {('-' if isinstance(n,ast.Term) else '')+n.id.name:n for n in nodes if isinstance(n,(ast.Message,ast.Term))}
def canon(n):
    if n is None:return None
    n.comment=None
    def normalize(x):
        if isinstance(x,ast.SelectExpression):
            exact=next((v for v in x.variants if isinstance(v.key,ast.NumberLiteral) and v.key.value=='1'),None)
            one=next((v for v in x.variants if isinstance(v.key,ast.Identifier) and v.key.name=='one'),None)
            if exact and one and exact.value.equals(one.value):x.variants.remove(one)
        if isinstance(x,ast.BaseNode):
            for k,v in vars(x).items():
                if k!='span':normalize(v)
        elif isinstance(x,list):
            for v in x:normalize(v)
    normalize(n)
    return serializer.serialize_entry(n).strip()
def raw(text,n):
    start=n.id.span.start-(1 if isinstance(n,ast.Term) else 0)
    return text[start:n.span.end]
files=git('diff','--name-only',args.base,'HEAD','--','*.ftl').decode().splitlines()
rows=[]
for file in files:
    prior=subprocess.run(['git','-C',str(args.old_checkout),'show',args.base+':'+file],capture_output=True)
    old=entries(prior.stdout.decode()) if prior.returncode==0 else {}
    ours_text=(args.old_checkout/file).read_text()
    ours=entries(ours_text)
    target=args.new_checkout/file
    text=target.read_text() if target.exists() else ''
    current=entries(text)
    edits=[];adds=[]
    for key,n in ours.items():
        before=canon(old.get(key));want=canon(n)
        if before==want:continue
        now=canon(current.get(key))
        if now==want:action='already-present'
        elif now!=before:action='review-conflict'
        elif key in current:
            c=current[key]
            edits.append((c.id.span.start-(1 if isinstance(c,ast.Term) else 0),c.span.end,raw(ours_text,n)))
            action='replace'
        else:
            adds.append(raw(ours_text,n));action='add'
        rows.append([file,key,action,before or '',now or '',want or ''])
    for start,end,value in sorted(edits,reverse=True):text=text[:start]+value+text[end:]
    if adds:text=text.rstrip()+'\n\n'+'\n\n'.join(adds)+'\n'
    if edits or adds:
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(text)
out=root/'qa/pr-reconcile.tsv'
with out.open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['file','key','action','old','new','reviewed'])
    w.writerows([[ '\n'.join(line.rstrip() for line in value.split('\n')) for value in row] for row in rows])
from collections import Counter
print(dict(Counter(r[2] for r in rows)))
