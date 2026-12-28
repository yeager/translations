import json,polib
out=[]
a={x['id']:x for x in json.load(open('openexpress-343-checks.json'))}
x=a[238842896];t=x['target'].copy();assert t[0].startswith('{count} positioner ')
t[0]=t[0].replace('{count} positioner ','{count} position ',1)
out.append({'url':x['url'],'source':x['source'],'before':x['target'],'after':t})
x=next(x for x in json.load(open('neodb-343-checks.json')) if x['id']==238852451)
t=x['target'].copy();assert 'Inline >!' in t[0];t[0]=t[0].replace('Inline >!','På samma rad >!')
out.append({'url':x['url'],'source':x['source'],'before':x['target'],'after':t})
json.dump(out,open('plural-344-plan.json','w'),ensure_ascii=False,indent=2)
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for x in out:
 for s,t in zip(x['source'],x['after']):p.append(polib.POEntry(msgid=s,msgstr=t))
p.save('plural-344-qa.po')
