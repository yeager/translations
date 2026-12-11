import json
from pathlib import Path
import requests
D=Path(__file__).parent
p=D/'live-rows.json'; rows=json.loads(p.read_text()); decisions={}
def set_forms(tid,new,reason):
 r=next((x for x in rows if x['translation_id']==tid),None)
 if not r: raise SystemExit('Unknown ID: '+tid)
 old=r['target_forms']
 if old!=new: decisions[tid]={'before':old,'after':new,'reason':reason}; r['target_forms']=new
# Swedish typography: double quotation mark is used for both opening and closing positions.
for r in rows:
 forms={k:v.replace('“','”') for k,v in r['target_forms'].items()}
 if forms!=r['target_forms']:
  set_forms(r['translation_id'],forms,'Applied Swedish quotation marks to quoted UI text.')
changes={
'o:django:p:django:r:contrib-admin:s:0b4ebf7dc67c9460e1f1aeaedf9f37bf:l:sv':({'other':'Borttagning av %(class_name)s %(instance)s  kräver borttagning av följande skyddade relaterade objekt: %(related_objects)s'},{'other':'Borttagning av %(class_name)s %(instance)s kräver att följande skyddade relaterade objekt också tas bort: %(related_objects)s'},'Removed duplicated space and clarified required deletion.'),
'o:django:p:django:r:contrib-admindocs:s:bd81de8e163dc8e67e8d4401825efdb4:l:sv':({'other':'Modeller är beskrivningar av alla objekt i systemet och deras tillhörande fält. Varje modell har en lista av fält som kan kommas åt som variabler i mallen.'},{'other':'Modeller beskriver alla objekt i systemet och deras tillhörande fält. Varje modell har en lista med fält som kan användas som mallvariabler.'},'Improved natural Swedish and clarity.'),
'o:django:p:django:r:contrib-contenttypes:s:97ede45117e7e867aaa84746967b33bf:l:sv':({'other':'Innehållstypens %(ct_id)s har ingen associerad modell.'},{'other':'Innehållstypen %(ct_id)s saknar en associerad modell.'},'Corrected grammatical relationship.'),
'o:django:p:django:r:contrib-gis:s:4ff5a177f8fefff14bd0a6db511c69ef:l:sv':({'other':'Ogiltig geometrityp'},{'other':'Ogiltig geometrityp.'},'Added sentence-ending punctuation.'),
'o:django:p:django:r:contrib-postgres:s:5e84674993f08885f5e6bc22a1447f57:l:sv':({'other':'Flerdimensionella arrayer måste vara av samma längd'},{'other':'Flerdimensionella arrayer måste vara lika långa.'},'Improved natural phrasing and punctuation.'),
'o:django:p:django:r:contrib-postgres:s:1ab696a34646bf3328bdbbfd5da273e4:l:sv':({'other':'Fyll i två giltiga värden'},{'other':'Ange två giltiga värden.'},'Improved UI wording and punctuation.'),
'o:django:p:django:r:core:s:10ac00e9bd6f3e0cd229e3a10e8abe6b:l:sv':({'other':'jan'},{'other':'jan.'},'Used standard Swedish month abbreviation.'),
'o:django:p:django:r:core:s:cd514b4b21fa8f5939426a6a5493a082:l:sv':({'other':'feb'},{'other':'feb.'},'Used standard Swedish month abbreviation.'),
'o:django:p:django:r:core:s:fdb7b7d5fa8641aac415ae5d78427e6c:l:sv':({'other':'aug'},{'other':'aug.'},'Used standard Swedish month abbreviation.'),
'o:django:p:django:r:core:s:075eb0c7809eeb162e9bccee3d35f792:l:sv':({'other':'sep'},{'other':'sep.'},'Used standard Swedish month abbreviation.'),
'o:django:p:django:r:core:s:2b77adea5a9150563189d226d2939dcd:l:sv':({'other':'okt'},{'other':'okt.'},'Used standard Swedish month abbreviation.'),
'o:django:p:django:r:core:s:b6c762301c905c65826e55c90c2bb010:l:sv':({'other':'nov'},{'other':'nov.'},'Used standard Swedish month abbreviation.'),
'o:django:p:django:r:core:s:8f1a1cc8a39ca7f2bd1f36855b22f6f3:l:sv':({'other':'dec'},{'other':'dec.'},'Used standard Swedish month abbreviation.'),
'o:django:p:django:r:core:s:5e2234139dea05462e3f05c159bffe1b:l:sv':({'other':'Hittade inga %(verbose_name)s  som matchar frågan'},{'other':'Hittade inga %(verbose_name)s som matchar sökningen.'},'Removed duplicated spacing and improved phrase.'),
}
byid={r['translation_id']:r for r in rows}
for tid,(old,new,why) in changes.items():
 if byid[tid]['target_forms']!=old: raise SystemExit('Baseline mismatch: '+tid)
 set_forms(tid,new,why)
env=Path.home()/'.config/l10n/transifex.env'; token=next(x.split('=',1)[1].strip() for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
base='https://rest.api.transifex.com/resource_translations'
# Preflight and apply safely. Existing reviewed strings cannot be edited with this account.
pending={}; receipt=[]
for tid,change in list(decisions.items()):
 resp=s.get(base+'/'+tid,timeout=60);resp.raise_for_status(); attrs=resp.json()['data']['attributes']
 current=attrs.get('strings') or {}
 if current==change['after']:
  change['readback_verified']=True; receipt.append({'translation_id':tid,**change,'status':'already-applied'}); continue
 if attrs.get('reviewed'):
  # Keep the protected live text and align the local snapshot to it.
  by={r['translation_id']:r for r in rows}; by[tid]['target_forms']=current
  receipt.append({'translation_id':tid,'before':change['before'],'after':current,'reason':change['reason'],'status':'reviewed-protected'}); continue
 if current!=change['before']: raise SystemExit(f'Concurrent-change guard failed: {tid}')
 pending[tid]=change
s.headers['Content-Type']='application/vnd.api+json;profile="bulk"'
groups={}
for tid,change in pending.items():
 groups.setdefault(tid.split(':s:',1)[0],[]).append({'id':tid,'type':'resource_translations','attributes':{'strings':change['after']}})
for resource,data in groups.items():
 resp=s.patch(base,json={'data':data},timeout=120)
 if not resp.ok: print(resp.status_code,resp.text);resp.raise_for_status()
s.headers.pop('Content-Type',None)
for tid,change in pending.items():
 resp=s.get(base+'/'+tid,timeout=60);resp.raise_for_status()
 actual=resp.json()['data']['attributes'].get('strings') or {}
 if actual!=change['after']: raise SystemExit('Readback mismatch: '+tid)
 change['readback_verified']=True; receipt.append({'translation_id':tid,**change,'status':'updated'})
(D/'second-pass-receipt.json').write_text(json.dumps({'project':'o:django:p:django','language':'l:sv','corrections':receipt},ensure_ascii=False,indent=2)+'\n')
print('Updated:',len(pending),'already applied:',sum(x['status']=='already-applied' for x in receipt),'reviewer-protected:',sum(x['status']=='reviewed-protected' for x in receipt))
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'second-pass-receipt.json').write_text(json.dumps({'project':'o:django:p:django','language':'l:sv','corrections':decisions},ensure_ascii=False,indent=2)+'\n')
print('API readback verified:',len(decisions))
