exec(open('/tmp/pypa-docutils-audit.py').read().split('bad=[]')[0])
def refs(t):
 d=new_document('fragment',settings=settings);Parser().parse(t,d)
 return collections.Counter((n.get('refname',''),n.get('refuri',''),bool(n.get('anonymous',False))) for n in d.findall(nodes.reference))
bad=[]
for u in a:
 if u['state']==100:continue
 x,y=refs(u['source'][0]),refs(u['target'][0])
 if x!=y:bad.append((u['id'],list((x-y).elements()),list((y-x).elements())))
print('Reference differences',len(bad))
for b in bad[:35]:print(b[0],str(b[1])[:110],str(b[2])[:110])
json.dump(bad,open('/tmp/pypa-link-results.json','w'),ensure_ascii=False,indent=2)
