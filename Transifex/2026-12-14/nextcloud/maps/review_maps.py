import json, pathlib, time, urllib.error, urllib.parse, urllib.request, re, xml.etree.ElementTree as ET
from collections import Counter
D=pathlib.Path(__file__).parent
TOKEN_FILE=pathlib.Path('/home/yeager/.config/l10n/transifex.env')
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in TOKEN_FILE.read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
RESOURCE='o:nextcloud:p:nextcloud:r:maps'; API='https://rest.api.transifex.com/resource_translations'
HEAD={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}

def get(url):
 err=None
 for n in range(6):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':HEAD['Authorization'],'Accept':HEAD['Accept']}),timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code not in (429,500,502,503,504):raise
   err=e;time.sleep(min(2**n,20))
  except (TimeoutError,urllib.error.URLError) as e:err=e;time.sleep(min(2**n,20))
 raise err

def fetch():
 q=urllib.parse.urlencode({'filter[resource]':RESOURCE,'filter[language]':'l:sv','include':'resource_string'});url=API+'?'+q;rows=[]
 while url:
  d=get(url);inc={x['id']:x for x in d.get('included',[]) if x.get('type')=='resource_strings'}
  for x in d['data']:
   a=x['attributes'];rel=x.get('relationships',{}).get('resource_string',{}).get('data',{});sid=rel.get('id');s=inc.get(sid,{}).get('attributes',{})
   rows.append({'source_id':sid,'translation_id':x['id'],'key':s.get('key'),'context':s.get('context'),'source':s.get('strings',{}),'target':a.get('strings') or {},'occurrences':s.get('occurrences'),'developer_comment':s.get('developer_comment'),'instructions':s.get('instructions'),'tags':s.get('tags'),'character_limit':s.get('character_limit'),'reviewed':a.get('reviewed'),'proofread':a.get('proofread')})
  url=d.get('links',{}).get('next')
 return rows

def patch(row,new):
 url=API+'/'+row['translation_id'];payload={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':new}}};body=json.dumps(payload,ensure_ascii=False).encode();err=None
 for n in range(6):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,data=body,headers=HEAD,method='PATCH'),timeout=45) as r:out=json.load(r)
   if out['data']['attributes'].get('strings')!=new:raise RuntimeError('write response mismatch '+row['translation_id'])
   actual=get(url)['data']['attributes'].get('strings') or {}
   if actual!=new:raise RuntimeError('readback mismatch '+row['translation_id'])
   return actual
  except urllib.error.HTTPError as e:
   detail=e.read().decode(errors='replace')
   if e.code not in (429,500,502,503,504):raise RuntimeError(f'PATCH failed {e.code}: {detail[:500]}')
   err=e;time.sleep(min(2**n,20))
  except (TimeoutError,urllib.error.URLError) as e:
   err=e
   try:
    actual=get(url)['data']['attributes'].get('strings') or {}
    if actual==new:return actual
   except Exception:pass
   time.sleep(min(2**n,20))
 raise err

# Position in the fresh API snapshot: manually reviewed corrections with source and UI context.
fix={
 24:{'other':'Personligt'},
 29:{'other':'Visa/dölj alla'},
 54:{'other':'Visa hela området'},
 59:{'other':'Lämna den delade kategorin'},
 85:{'other':'Placera foton på kartan'},
 86:{'other':'Placera kontakten på kartan'},
 112:{'other':'Registrera Kartor för att öppna geo:-länkar'},
 113:{'other':'Öppna geo:-länkar från andra appar och webbplatser i Kartor'},
 145:{'other':'Sammanlagd stigning'},
 169:{'other':'Öppna i Kontakter'},
 179:{'other':'Visa hela området'},
 195:{'other':'Lägg till en adress i kontakten'},
 225:{'other':'Ruttplanering är för närvarande inaktiverad.'},
 226:{'other':'Lägg till en tjänst för ruttplanering'},
 227:{'other':'Visa hela rutten'},
 239:{'other':'Inställningar för ruttplanering i Kartor'},
 240:{'other':'För att aktivera ruttplanering måste du konfigurera en ruttplaneringsmotor nedan.'},
 243:{'other':'Lämna URL-fälten tomma för att inaktivera OSRM som ruttplaneringstjänst.'},
 249:{'other':'Ange API-nyckeln för Mapbox-tjänsten för ruttplanering.'},
 250:{'other':'Lämna tomt för att inaktivera.'},
 253:{'other':'Ange URL och grundläggande autentisering för style.json för OpenStreetMap-vektorkartor med MapLibre-GL-JS.'},
 254:{'other':'URL för MapLibres gatustil'},
 255:{'other':'Grundläggande autentisering vid behov. Formatet är &quot;user:password&quot;'},
 256:{'other':'Stöd för PMTiles-protokollet'},
 259:{'other':'Webbläsaren kan inte registrera Kartor för att öppna geo:-länkar'},
 261:{'other':'Det gick inte att registrera Kartor för att öppna geo:-länkar'},
 275:{'one':'Plats sparad','other':'Alla %n platser har sparats'},
 276:{'other':'{r} av {i} platser har sparats'},
 287:{'other':'Importera favoriter från GeoJSON (Google Maps), GPX (OsmAnd, Nextcloud Maps) eller KMZ/KML (F-Droid Maps, Maps.me, Marble)'},
 306:{'other':'Importera enheter från en GPX-fil (Nextcloud Maps) eller en KML-/KMZ-fil (Google Timeline)'},
 310:{'other':'Välj mapp med bilder som ska placeras'},
 314:{'other':'Avbryt tillägg av favorit'},
 330:{'other':'Vad vill du placera?'},
 333:{'other':'Välj mapp med foton som ska placeras'},
 386:{'other':'Ta avfarten {modifier}'},
}
why={24:'Termbanken rekommenderar Personligt för kategorin Personal; källkoden visar att detta är standardkategorin för favoriter.',29:'Källkoden visar att åtgärden växlar synligheten för alla kontakter, enheter eller favoriter; Visa/dölj alla beskriver funktionen.',54:'Kortare och tydligare svensk knapptext för att zooma så att hela innehållet ryms.',59:'Förtydligar att användaren lämnar den delade favoritkategorin.',85:'Förtydligar att foton placeras på kartan.',86:'Förtydligar att den valda kontakten placeras på kartan.',112:'Använder den svenska appbenämningen Kartor och bevarar geo:-länkprotokollet.',113:'Använder Kartor konsekvent som svensk appbenämning.',145:'Sammanlagd stigning är den etablerade och idiomatiska termen för elevation gain.',169:'Använder appens svenska namn Kontakter.',179:'Kort och begriplig knapptext för att zooma till objektens geografiska utbredning.',195:'Rättar idiomatisk preposition för att lägga en adress i en kontakt.',225:'Använder ruttplanering konsekvent för funktionen att beräkna en rutt.',226:'Förtydligar vad tjänsten används till.',227:'Gör kartåtgärden kort och begriplig.',239:'Använder konsekvent termen ruttplanering och appnamnet Kartor.',240:'Använder konsekvent termen ruttplanering.',243:'Förtydligar att OSRM stängs av som ruttplaneringstjänst.',249:'Förtydligar att API-nyckeln gäller Mapboxs tjänst för ruttplanering.',250:'Återställer det underförstådda fältet på idiomatisk svenska.',253:'Gör beskrivningen naturligare och använder vektorkartor.',254:'Rättar betydelsen till URL för MapLibres gatustil.',255:'Bevarar den bokstavliga konfigurationssyntaxen user:password.',256:'Rättar grammatiken i checkboxetiketten och lägger till bindestreck i protokollnamnet.',259:'Använder appnamnet Kartor och bevarar geo:-protokollet.',261:'Använder appnamnet Kartor och bevarar geo:-protokollet.',275:'Rättar den singulara statusformen och gör den plurala formen idiomatisk.',276:'Rättar meningsbyggnaden för statusmeddelandet.',287:'Radgranskad; bevarar oförändrade produktnamn för externa appar och normaliserar filformatens versaler.',306:'Bevarar produktnamnen Nextcloud Maps och Google Timeline och förtydligar filformaten.',310:'Gör mapptermen konsekvent och förtydligar att bilderna placeras.',314:'Rättar den felaktiga konstruktionen Avbryt att lägga till.',330:'Lägger till frågetecken i en fråga.',333:'Gör mapptermen konsekvent med andra väljdialoger.',386:'Tar bort den felaktiga dubbla prepositionen i ruttinstruktionen.'}

base=json.loads((D/'maps-live-fresh.json').read_text()); orig=base['rows']
if len(orig)!=389:raise RuntimeError('Expected 389 snapshot rows')
live=fetch()
if len(live)!=389:raise RuntimeError(f'Live map row count changed: {len(live)}')
byid={r['source_id']:r for r in live}
for i,r in enumerate(orig,1):
 cur=byid.get(r['source_id'])
 if not cur or cur['source']!=r['source'] or cur['target']!=r['target']:
  raise RuntimeError(f'Live data drift before review at row {i}; stop and reconcile')

review=[]; blocked=[];changed=[]
phre=re.compile(r'%(?:\d+\$)?[a-zA-Z]|\{[^{}]+\}')
def ph(s):return Counter(phre.findall(s))
for i,r0 in enumerate(orig,1):
 row=dict(r0);before=r0['target'];after=dict(before)
 if i in fix:after=fix[i]
 for form,source in row['source'].items():
  if form not in after:raise RuntimeError(f'missing target form {form} row {i}')
  if ph(source)!=ph(after[form]):raise RuntimeError(f'placeholder mismatch row {i}: {ph(source)} vs {ph(after[form])}')
 if after!=before:
  try:
   row['target_after']=patch(row,after);row['decision']='change';row['api_readback']=True;changed.append(i)
  except RuntimeError as e:
   if 'PATCH failed 403' not in str(e):raise
   row['target_after']=before;row['proposed_target']=after;row['decision']='blocked';row['block_reason']=str(e);row['api_readback']=True;blocked.append(i)
 else:
  row['target_after']=before;row['decision']='keep';row['api_readback']=True
 row['target_before']=before;row['position']=i
 row['review_reason']=why.get(i,'Befintlig svenska behålls efter kontroll av betydelse, sammanhang, grammatik, terminologi och platshållare.')
 row['review_date']='2026-12-14';row['review_flag_before']=row['reviewed'];row['proofread_flag_before']=row['proofread']
 review.append(row)
 if i%40==0:print(f'row {i}/389 reviewed',flush=True)

final=fetch();fmap={r['source_id']:r for r in final}
if len(final)!=389:raise RuntimeError('Live row count changed during review')
for row in review:
 live=fmap.get(row['source_id'])
 if not live or live['source']!=row['source'] or live['target']!=row['target_after']:raise RuntimeError('Final API reconciliation failed for '+row['source_id'])
 row['reviewed']=live['reviewed'];row['proofread']=live['proofread']

batchdir=D/'batches';batchdir.mkdir(exist_ok=True)
for start in range(1,390,40):
 chunk=review[start-1:start+39]
 if not chunk:continue
 b={'project':'Nextcloud','resource':'maps','batch':(start-1)//40+1,'start_position':start,'end_position':start+len(chunk)-1,'date':'2026-12-14','row_count':len(chunk),'rows':chunk}
 (batchdir/f'maps-batch-{(start-1)//40+1:02}-reviewed.json').write_text(json.dumps(b,ensure_ascii=False,indent=2)+'\n')
full={'project':'Nextcloud','resource':'maps','date':'2026-12-14','row_count':len(review),'rows':review}
(D/'maps-reviewed.json').write_text(json.dumps(full,ensure_ascii=False,indent=2)+'\n')
(D/'maps-live-final.json').write_text(json.dumps({'project':'Nextcloud','resource':'maps','date':'2026-12-14','row_count':len(final),'rows':final},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':len(review),'changes':changed,'change_count':len(changed),'blocked':blocked,'empty_targets':sum(not any(x['target'].values()) for x in final),'reviewed_true':sum(bool(x['reviewed']) for x in final)},ensure_ascii=False))
