import requests,json,time
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
rows=json.load(open('ferret-332-live-checks.json'))
fix={
 "Couldn't read it this time. The photo is kept with its photos.":"Det gick inte att läsa den den här gången. Fotot sparas tillsammans med de andra fotona.",
 "sump pump":"länspump",
 "Miles":"Engelska mil",
 "{kwh} kWh per 100 miles":"{kwh} kWh per 100 mi",
}
fix["Couldn't read it this time. The photo is kept with its photos."]="Det gick inte att läsa den här gången. Fotot sparas tillsammans med de andra fotona."
out=[]
for x in rows:
 src=x['source'][0]
 if src not in fix:continue
 r=s.get(x['url'],timeout=60);r.raise_for_status();cur=r.json()
 assert cur['target']==x['target'] and cur['source']==x['source'],src
 time.sleep(2)
 r=s.patch(x['url'],json={'target':[fix[src]],'state':20},timeout=60);r.raise_for_status()
 time.sleep(2)
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[fix[src]]
 out.append({'source':src,'before':x['target'][0],'after':fix[src]})
 time.sleep(2)
json.dump(out,open('ferret-332-readback.json','w'),ensure_ascii=False,indent=2)
print('Verified',len(out))
