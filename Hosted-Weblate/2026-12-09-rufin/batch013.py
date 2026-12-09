import json,re,urllib.request
from pathlib import Path
D=Path(__file__).parent;rows=json.loads((D/'live-units.json').read_text());T={1201:'Spela upp radio senare',1202:'Spela upp radio härnäst',1203:'Spela upp radio',1204:'Spela upp låten och tryck på Tidsätt rad när raden märkt Nästa börjar',1205:'Spela upp spår',1206:'Spela upp',1207:'Spela upp/Pausa',1208:'Uppspelningsreglage',1209:'Uppspelningsposition',1210:'Uppspelningshastighet',1211:'Uppspelning',1212:'Spelad',1213:'Spelare',1214:'Spelar från {}',1215:'Spelar från',1216:'Spelar upp på den här enheten',1217:'Spelar upp på {device}',1218:'Spelar upp ström',1219:'Spelar upp',1220:'Spellistefil',1221:'Spellistefilen har ändrats',1222:'Spellistefiler',1223:'Spellistans namn',1224:'Spellisteordning',1225:'Spellisteradio',1226:'Spår i spellista',1227:'Spellista',1228:'Spellistor',1229:'Spelar upp en tyst ton genom den och pausar det som spelas',1230:'Spelar upp från',1231:'Spelar upp musiken från den här enheten på de andra',1232:'Spelar upp',1233:'Plex-konto',1234:'Plex',1235:'Pop',1236:'Port',1237:'Position',1238:'Förförstärkning',1239:'Föredra unika spårbilder',1240:'Föredra serverns låttexter',1241:'Inställningar',1242:'Föredraget undertextspråk',1243:'Förbereder biblioteket …',1244:'Närvaro och länkar',1245:'Behåll kanaler',1246:'Behåll tonhöjd',1247:'Förinställningstext',1248:'Förinställning',1249:'Förinställningar',1250:'Hindra automatiska metadatauppdateringar från att ersätta dessa värden',1251:'Föregående spår',1252:'Föregående album',1253:'Föregående ljudenhet',1254:'Föregående sida',1255:'Föregående period',1256:'Föregående',1257:'Sekretess och säkerhet',1258:'Integritetspolicy',1259:'Privat läge är av',1260:'Privat läge är på',1261:'Privat läge är på, så Rufin hämtar inte den japanska ordboken',1262:'Privat läge',1263:'Profilens PIN-kod',1264:'Profilen är uppdaterad',1265:'Protokoll',1266:'Leverantörer',1267:'Strömning via Rufins proxy',1268:'Offentliga reläservrar',1269:'Offentlig',1270:'Lila',1271:'Q',1272:'Kvalitet',1273:'Köhistorik',1274:'Antal köspår som visas',1275:'Kö',1276:'Köad',1277:'Snabbanslutningskod',1278:'Snabbanslutning',1279:'Snabbmix',1280:'Avsluta Rufin',1281:'Avsluta',1282:'Radio',1283:'Upphöjda paneler i mörkt läge',1284:'Upphöjda paneler i ljust läge',1285:'Upphöjda paneler',1286:'Slumpmässig',1287:'Intervallmarkering',1288:'Frekvenser',1289:'Betyg',1290:'Betyg',1291:'Läser taggar …',1292:'Klar',1293:'Tar emot profil',1294:'Senaste sökningar',1295:'Nyligen tillagda',1296:'Nyligen hörda låtar',1297:'Nyligen spelade',1298:'Nyligen utgivna',1299:'Rekommenderas när servern tillhandahåller en',1300:'Anslut igen'}
sel=[r for r in rows if 1201<=r['position']<=1300]
if len(sel)!=100:raise ValueError('incomplete')
for r in sel:
 s=r['source'][0];t=T[r['position']];t0=t[0] if isinstance(t,list) else t;ph=lambda v:sorted(re.findall(r'\{[^{}]*\}|%(?:\d+\$)?[a-zA-Z]|%%',v))
 if ph(s)!=ph(t0):raise ValueError((r['position'],ph(s),ph(t0)))
cfg=Path('/home/yeager/.config/l10n/hosted-weblate.env').read_text().splitlines();token=next(x.split('=',1)[1].strip() for x in cfg if x.startswith('HOSTED_WEBLATE_TOKEN='))
def call(method,url,payload=None):
 data=None if payload is None else json.dumps(payload,ensure_ascii=False).encode();q=urllib.request.Request(url,data=data,method=method,headers={'Authorization':'Token '+token,'Accept':'application/json','Content-Type':'application/json'});return json.load(urllib.request.urlopen(q,timeout=60))
for r in sel:
 t=T[r['position']];forms=t if isinstance(t,list) else [t]
 if len(forms)!=len(r['source']):raise ValueError(f'plural {r["position"]}')
 call('PATCH',r['url'],{'target':forms,'state':20})
print('SAVED',len(sel),flush=True)
live=[];url='https://hosted.weblate.org/api/translations/rufin/app/sv/units/?page_size=100'
while url:
 p=call('GET',url);live.extend(p['results']);url=p['next']
byid={u['id']:u for u in live};audit=[]
for r in sel:
 u=byid[r['id']];forms=T[r['position']] if isinstance(T[r['position']],list) else [T[r['position']]];ok=u['target']==forms and u['state']==20 and not u['fuzzy'];audit.append({'position':r['position'],'id':r['id'],'source':r['source'],'target':u['target'],'api_readback':ok})
 if not ok:raise RuntimeError(f'readback {r["position"]}')
(D/'batch-013-review.json').write_text(json.dumps({'project':'Rufin','component':'app','language':'sv','positions':'1201-1300','reviewed':100,'updated':100,'read_back':sum(a['api_readback'] for a in audit),'changes':audit},ensure_ascii=False,indent=2)+'\n');(D/'live-units-after-batch013.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n');print('VERIFIED',len(audit),'TOTAL',len(live),'TRANSLATED',sum(u['translated'] for u in live),flush=True)
