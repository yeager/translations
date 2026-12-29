import pathlib,json,collections,re,sys
b=pathlib.Path(__file__).parent;o=b/'peach-remaining-557';c=sys.argv[1];d=o/(c+'-built')
j=json.loads((d/'base.json').read_text());pending=json.loads((d/'pending.json').read_text());skip=json.loads((d/'skipped.json').read_text())
neutral=dict(l.split('|',1) for l in (o/(c+'-neutral.tsv')).read_text().splitlines());rx=re.compile(r'\{\{[^{}]+\}\}')
for r in pending:
 k=r['key'];t=neutral[k]
 if r['source']!=r['source'].strip() or r.get('other','')!=r.get('other','').strip():skip.append(k);continue
 a=set(rx.findall(r['source']));z=set(rx.findall(r.get('other',r['source'])));v=set(rx.findall(t))
 assert a&z<=v<=a|z,(k,a,z,v)
 node=j;parts=k.split('.')
 for p in parts[:-1]:node=node.setdefault(p,{})
 node[parts[-1]]=t
(d/'upload.json').write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
(d/'omitted.json').write_text(json.dumps(skip,ensure_ascii=False,indent=2)+'\n')
print('Omitted',len(skip))
