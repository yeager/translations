import json,time,requests
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
data=json.load(open('live-checks-444.json'))
fix={
'omniget/frontend-json':{
'Composite of KDA, kill participation, damage, damage taken, gold, vision and CS share, scored 0-10':'Sammanvägt mått av KDA, deltagande i elimineringar, utdelad och mottagen skada, guld, synkontroll och andel CS. Poäng 0–10.',
'Search icons by name or id':'Sök efter ikoner efter namn eller ID',
},
'openexpress/openexpress':{
'If the device is not locked and is not asking for anything, unplug the cable and plug it in again.':'Om enheten inte är låst och inte begär något, koppla loss kabeln och anslut den igen.',
'If it is not locked and is not asking for anything, unplug the cable and plug it in again.':'Om enheten inte är låst och inte begär något, koppla loss kabeln och anslut den igen.',
},
'nextcloud-budget/budget':{
'{count} split total rows will be skipped; the parts of each split are imported instead':'{count} summarader för delade transaktioner hoppas över. Delposterna i varje uppdelning importeras i stället',
'A factory reset will permanently delete ALL of your data including:':'En fabriksåterställning raderar ALLA dina data permanent, inklusive',
}}
out=[]
def req(method,url,**kw):
 for i in range(5):
  r=s.request(method,url,timeout=60,**kw)
  if r.status_code!=429:r.raise_for_status();return r
  delay=int(r.headers.get('Retry-After','60'))
  if delay>180:raise RuntimeError('Rate limited '+str(delay))
  time.sleep(delay+2)
 raise RuntimeError('Rate limited')
for key,items in fix.items():
 for source,target in items.items():
  matches=[x for x in data[key] if x['source']==[source]]
  if len(matches)!=1:raise RuntimeError('Ambiguous source '+source)
  x=matches[0];j=req('GET',x['url']).json();time.sleep(3)
  if j['source']!=x['source'] or j['target']!=x['target']:
   out.append({'context':x['context'],'status':'skipped_changed'});continue
  req('PATCH',x['url'],json={'target':[target],'state':20});time.sleep(3)
  after=req('GET',x['url']).json();time.sleep(3)
  out.append({'project':key,'context':x['context'],'source':x['source'],'before':x['target'],'proposed':target,'readback':after['target'],'status':'verified' if after['target']==[target] else 'readback_mismatch'})
  open('live-corrections-445.json','w').write(json.dumps(out,ensure_ascii=False,indent=2))
  print(key,x['context'],out[-1]['status'],flush=True)
