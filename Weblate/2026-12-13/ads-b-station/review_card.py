import json,re,time
from pathlib import Path
import requests
B=Path('/home/yeager/Dokument/ChatGPT/Github/translations/Weblate/2026-12-13/ads-b-station'); rows=json.loads((B/'card-units.json').read_text())['results']; by={r['id']:r for r in rows}
e=dict(x.split('=',1) for x in Path('/home/yeager/.config/l10n/hosted-weblate.env').read_text().splitlines() if '=' in x);s=requests.Session();s.headers.update({'Authorization':'Token '+e['HOSTED_WEBLATE_TOKEN'],'Content-Type':'application/json'})
T={232127425:'Överflygning nu',232127426:'Senaste överflygningen',232127427:'Inget flygplan rakt ovanför just nu',232127428:'Ingen ADS-B-station med en mottagare hittades.',232127429:'Även i närheten',232127430:'på marken',232127431:'Foto',232127432:'mottaget',232127433:'Station',232127434:'Längsta mottagningsavstånd',232127435:'Längsta mottagningsavstånd senaste 24 timmarna',232127436:'Inga flygplan med position',232127437:'N',232127438:'Ö',232127439:'S',232127440:'V',232127441:'Flygplan kring stationen',232127442:'Visa flygplan i närheten',232127443:'Visa flygplatser',232127444:'Högsta antal närliggande flygplan',232127445:'Visa stationens status',232127446:'Sök efter flygning, registreringsbeteckning eller typ',232127447:'Överflygningar i dag',232127448:'Mottagna flygplan',232127449:'Flygning',232127450:'Hastighet',232127451:'Höjd',232127452:'Avstånd',232127453:'Riktning',232127454:'Typ',232127455:'Signal (dBFS)',232127456:'Tid',232127457:'Synlig tid',232127458:'Lista',232127459:'Vad flyger just nu',232127460:'Dagens överflygningar',232127461:'Inga flygplan har passerat ännu i dag',232127462:'Närmast',232127463:'Starkaste signalen',232127464:'Stäng',232127465:'Mer information',232127466:'På bevakningslistan',232127467:'Nödsituation',232127468:'Kapning',232127469:'Nödsituation: radiobortfall',232127470:'Nödsituation: havererad',232127471:'Rubrik',232127472:'Radar och karta',232127473:'Flygplan och station',232127474:'Karta',232127475:'Radar',232127476:'Karta med gator',232127477:'Ingen karta',232127478:'Radarskala',232127479:'Automatisk, anpassad efter flygplanen',232127480:'Automatisk, anpassad efter mottagningsräckvidden',232127481:'Fast',232127482:'Fast räckvidd, i stationens måttenheter',232127483:'Högsta visade höjd, i stationens måttenheter',232127484:'Höjdfärger',232127485:'Regnbåge, som i tar1090',232127486:'Gul till blå, för färgblindhet',232127487:'Flygbolag',232127488:'Övrigt',232127489:'Helikopter',232127490:'Militär',232127491:'Ingen position',232127492:'Mottagen, men inte på radarn: utan position eller med en orimlig position',232127493:'Lätt flygplan',232127494:'Litet flygplan',232127495:'Stort flygplan',232127496:'Stort flygplan',232127497:'Tungt flygplan',232127498:'Högpresterande flygplan',232127499:'Helikopter',232127500:'Segelflygplan',232127501:'Ballong',232127502:'Fallskärmshoppare',232127503:'Ultralätt flygplan',232127504:'Drönare',232127505:'Rymdfarkost',232127506:'Utryckningsfordon',232127507:'Servicefordon',232127508:'vind',232127509:'rollvinkel',232127510:'Söker efter rutten…',232127511:'Ingen känd rutt',232127512:'Det gick inte att hitta rutten',232127513:'Passerar {distance} härifrån om {time}',232127514:'Lägg till på bevakningslistan',232127515:'Det gick inte att lägga till flygplanet'}
updates=[]
for i,t in T.items():
 r=by[i]
 if i!=232127425 and r['state']!=0: raise SystemExit(f'not empty: {i} state {r["state"]}')
 src=r['source'][0]
 if sorted(re.findall(r'\{[^{}]+\}',src))!=sorted(re.findall(r'\{[^{}]+\}',t)):raise SystemExit(f'placeholder mismatch {i}')
 updates.append({'id':i,'source':src,'context':r.get('context'),'before':r['target'],'after':[t]})
for x in updates:
 if x['id']==232127425: x['before']=['']; continue
 q=s.patch(f'https://hosted.weblate.org/api/units/{x["id"]}/',json={'target':x['after'],'state':20,'fuzzy':False})
 if q.status_code not in (200,202):raise SystemExit(f'PATCH {x["id"]} {q.status_code} {q.text[:300]}')
 q=s.get(f'https://hosted.weblate.org/api/units/{x["id"]}/');q.raise_for_status();d=q.json()
 if d.get('target')!=x['after'] or d.get('state')!=20:raise SystemExit(f'readback {x["id"]} {d.get("target")} state {d.get("state")}')
 time.sleep(.15)
(B/'card-api-review.json').write_text(json.dumps({'updated':len(updates),'verified':len(updates),'rows':updates},ensure_ascii=False,indent=2)+'\n')
print('updated and verified',len(updates))
