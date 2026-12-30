import json,re,collections
a=json.load(open('/tmp/comfy-node-en-current.json'));b=json.load(open('/tmp/comfy-node-sv-current.json'))
def flat(x,p=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+(k,))
 else:yield p,x
b=dict(flat(b));seen=set();rows=[]
for k,s in flat(a):
 t=b.get(k)
 if not isinstance(s,str) or not isinstance(t,str) or s in seen:continue
 seen.add(s)
 nums=lambda x:collections.Counter(re.findall(r'(?<![\w])\d+(?:\.\d+)?',x))
 missing=nums(s)-nums(t.replace(',','.'))
 if missing:rows.append(('.'.join(k),dict(missing),s,t))
json.dump(rows,open('/tmp/comfy-numeric-audit.json','w'),ensure_ascii=False,indent=2)
print('Numeric candidates',len(rows))
for r in rows[:45]:print(r[0],r[1], '|',r[2][:150],'|',r[3][:150])
