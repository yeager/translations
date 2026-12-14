import json,pathlib,time,urllib.error,urllib.parse,urllib.request,re
from collections import Counter
D=pathlib.Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
RESOURCE='o:nextcloud:p:nextcloud:r:memegen';API='https://rest.api.transifex.com/resource_translations';HEAD={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}

def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':HEAD['Authorization'],'Accept':HEAD['Accept']}),timeout=45) as r:return json.load(r)
def fetch():
 q=urllib.parse.urlencode({'filter[resource]':RESOURCE,'filter[language]':'l:sv','include':'resource_string'});url=API+'?'+q;out=[]
 while url:
  d=get(url);inc={x['id']:x for x in d.get('included',[]) if x.get('type')=='resource_strings'}
  for x in d['data']:
   a=x['attributes'];rel=x.get('relationships',{}).get('resource_string',{}).get('data',{});sid=rel.get('id');s=inc.get(sid,{}).get('attributes',{})
   out.append({'source_id':sid,'translation_id':x['id'],'key':s.get('key'),'context':s.get('context'),'source':s.get('strings',{}),'target':a.get('strings') or {},'occurrences':s.get('occurrences'),'developer_comment':s.get('developer_comment'),'instructions':s.get('instructions'),'tags':s.get('tags'),'character_limit':s.get('character_limit'),'reviewed':a.get('reviewed'),'proofread':a.get('proofread')})
  url=d.get('links',{}).get('next')
 return out
def patch(row,new):
 payload={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':new}}}
 req=urllib.request.Request(API+'/'+row['translation_id'],data=json.dumps(payload,ensure_ascii=False).encode(),headers=HEAD,method='PATCH')
 with urllib.request.urlopen(req,timeout=45) as z:written=json.load(z)['data']['attributes']['strings']
 live=get(API+'/'+row['translation_id'])['data']['attributes'].get('strings') or {}
 if written!=new or live!=new:raise RuntimeError('API readback mismatch '+row['translation_id'])
 return live

fix={
 2:{'other':'Memegen-mem'},
 5:{'other':'Ett verktyg för att välja en memmall och lägga till egen text med hjälp av smartväljaren.'},
 6:{'other':'Lägg till text i ditt mem'},
 7:{'other':'Läser in mem'},
 8:{'other':'Använd det här memet'},
 12:{'other':'Memegen-memväljare'},
 16:{'other':'Läser in memmall'}
}
why={2:'Använder Isofs rekommenderade svenska form mem i stället för meme.',5:'Använder mem/memmall enligt Isof och gör klart att användaren lägger text i memet, inte bildtexter under bilden.',6:'Använder Isofs rekommenderade ordform mem i stället för meme.',7:'Använder Isofs rekommenderade ordform mem i stället för meme.',8:'Använder Isofs rekommenderade böjning ett mem – memet.',12:'Använder mem i sammansättningen enligt Isofs rekommendation om mem- som förled.',16:'Använder memmall enligt Isofs rekommendation om mem- som förled.'}
base=json.loads((D/'memegen-live-fresh.json').read_text());old=base['rows'];live=fetch()
if len(live)!=len(old):raise RuntimeError(f'Row count drift {len(old)}->{len(live)}')
for i,(a,b) in enumerate(zip(old,live),1):
 if a['source_id']!=b['source_id'] or a['source']!=b['source'] or a['target']!=b['target']:raise RuntimeError(f'API drift at row {i}; reconcile first')
phre=re.compile(r'%(?:\d+\$)?[a-zA-Z]|\{[^{}]+\}')
def ph(s):return Counter(phre.findall(s))
rows=[]
for i,r in enumerate(old,1):
 row=dict(r);before=r['target'];after=fix.get(i,before)
 for form,source in r['source'].items():
  if form not in after or ph(source)!=ph(after[form]):raise RuntimeError(f'form/placeholder mismatch row {i}')
 if after!=before:
  row['target_after']=patch(row,after);row['decision']='change';row['api_readback']=True
 else:row['target_after']=before;row['decision']='keep';row['api_readback']=True
 row['target_before']=before;row['position']=i;row['review_reason']=why.get(i,'Befintlig svenska behålls efter kontroll av betydelse, sammanhang, grammatik, produktnamn och terminologi.')
 row['review_date']='2026-12-14';row['review_flag_before']=row['reviewed'];row['proofread_flag_before']=row['proofread']
 rows.append(row)
final=fetch();fm={r['source_id']:r for r in final}
for r in rows:
 f=fm.get(r['source_id'])
 if not f or f['source']!=r['source'] or f['target']!=r['target_after']:raise RuntimeError('Final live mismatch '+str(r['source_id']))
 r['reviewed']=f['reviewed'];r['proofread']=f['proofread']
(D/'memegen-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'memegen','date':'2026-12-14','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
(D/'memegen-live-final.json').write_text(json.dumps({'project':'Nextcloud','resource':'memegen','date':'2026-12-14','row_count':len(final),'rows':final},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':len(rows),'changes':[r['position'] for r in rows if r['decision']=='change'],'empty_targets':sum(not any(x['target'].values()) for x in final),'reviewed_flags_true':sum(bool(x['reviewed']) for x in final)},ensure_ascii=False))
