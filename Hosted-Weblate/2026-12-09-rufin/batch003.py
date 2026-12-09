import json,re,urllib.request
from pathlib import Path
D=Path(__file__).parent; rows=json.loads((D/'live-units.json').read_text());T={201:'Ljudbehandling är inte tillgänglig vid strömning till annan enhet',202:'Ljud',203:'Audioscrobbler-API',204:'Augusti {year}',205:'Autentisering',206:'Tröskel för automatisk påfyllning av DJ-kön',207:'Automatisk DJ',208:'AutoEQ/APO',209:'AutoEQ har profiler för de här hörlurarna',210:'Hörlursprofiler i AutoEQ',211:'AutoEQ: importera, byt namn och ta bort',212:'Automatiska säkerhetskopior',213:'Automatiskt marginalutrymme',214:'Automatisk förförstärkning',215:'Automatiska uppdateringar',216:'Automatisk',217:'Automatiseringsappar kan spela upp, pausa och starta det du väljer åt dem',218:'Automatisering',219:'Avatarer',220:'BPM',221:'Bakåt 2 sek',222:'Tillbaka i rummet',223:'Tillbaka',224:'Oskärpa i bakgrunden',225:'Bakgrund',226:'Säkerhetskopieringsmapp',227:'Lösenord för säkerhetskopia',228:'Säkerhetskopian exporterades',229:'Det gick inte att säkerhetskopiera: {error}',230:'Säkerhetskopian återställdes med varningar: {warnings}',231:'Säkerhetskopian återställdes',232:'Säkerhetskopior',233:'Balans',234:'Bandlayout',235:'Bandpassfilter',236:'Band',237:'Antal staplar',238:'Stapelmellanrum (px)',239:'Bas',240:'Bärartoken (WebDAV)',241:'Bärartoken',242:'Beteende',243:'Under varje rad',244:'Bredvid omslaget',245:'Bitdjup',246:'Bitperfekt vid {rates} kHz',247:'Bitperfekt uppspelning',248:'Inställningar för bitperfekt uppspelning',249:'Bitperfekt',250:'Bithastighet',251:'Bitström',252:'Block',253:'Blå',254:'Nedre fält',255:'Rutans opacitet',256:'Ramar runt vyer',257:'Ljusstyrka (%)',258:'Ljusstyrka {}',259:'Inbyggd',260:'Efter låttext',261:'Efter titel',262:'C',263:'CUE-fil',264:'Mellanlagra strömmade spår',265:'Cache',266:'Cachade data',267:'Cachad',268:'Mellanlagrar biblioteket',269:'Mellanlagrar det lokala biblioteket …',270:'Beräknar fingeravtryck …',271:'Avbryt nedladdningen och ta bort hämtade objekt',272:'Avbryt nedladdningen',273:'Avbryt',274:'Strömningsformat',275:'Ändringar i strömning gäller nästa ström',276:'Strömningsnätverk',277:'Strömning',278:'Centrera',279:'Centrerade staplar',280:'Certifikatutfärdare (PEM)',281:'Byt profil',282:'Byt lagring av hemligheter',283:'Byt källa',284:'Ändra sorteringsordning',285:'Ändra',286:'Ändringar hittas varje timme',287:['Ändringen gäller {count} spår','Ändringarna gäller {count} spår'],288:'Ändringarna gäller {count} spår',289:'Ändringarna börjar gälla när Rufin startas om',290:'Kanaler',291:'Chatt ({count})',292:'Chatta på Matrix',293:'Chatt',294:'Sök efter uppdateringar',295:'Kontrollera',296:'Kontrollerar användartoken …',297:'Kontrollerar med en testton …',298:'Välj mapp',299:'Välj server',300:'Välj en enhet för bitperfekt uppspelning'}
sel=[r for r in rows if 201<=r['position']<=300]
if len(sel)!=100:raise ValueError('incomplete')
for r in sel:
 s=r['source'][0];t=T[r['position']]; t0=t[0] if isinstance(t,list) else t; ph=lambda v:sorted(re.findall(r'\{[^{}]*\}|%(?:\d+\$)?[a-zA-Z]|%%',v))
 if ph(s)!=ph(t0):raise ValueError((r['position'],ph(s),ph(t)))
cfg=Path('/home/yeager/.config/l10n/hosted-weblate.env').read_text().splitlines();token=next(x.split('=',1)[1].strip() for x in cfg if x.startswith('HOSTED_WEBLATE_TOKEN='))
def call(method,url,payload=None):
 data=None if payload is None else json.dumps(payload,ensure_ascii=False).encode();q=urllib.request.Request(url,data=data,method=method,headers={'Authorization':'Token '+token,'Accept':'application/json','Content-Type':'application/json'});return json.load(urllib.request.urlopen(q,timeout=60))
for r in sel:
 t=T[r['position']]; t=[t] if isinstance(t,str) else t
 # use exact target form count for Weblate plural units
 if len(t)!=len(r['source']): raise ValueError(f'plural form mismatch {r["position"]}')
 call('PATCH',r['url'],{'target':t,'state':20})
print('SAVED',len(sel),flush=True)
live=[];url='https://hosted.weblate.org/api/translations/rufin/app/sv/units/?page_size=100'
while url:
 p=call('GET',url);live.extend(p['results']);url=p['next']
byid={u['id']:u for u in live};audit=[]
for r in sel:
 u=byid[r['id']];ok=u['target']==(T[r['position']] if isinstance(T[r['position']],list) else [T[r['position']]]) and u['state']==20 and not u['fuzzy'];audit.append({'position':r['position'],'id':r['id'],'source':r['source'],'target':u['target'],'api_readback':ok})
 if not ok:raise RuntimeError(f"readback failed {r['position']}")
(D/'batch-003-review.json').write_text(json.dumps({'project':'Rufin','component':'app','language':'sv','positions':'201-300','reviewed':100,'updated':100,'read_back':sum(a['api_readback'] for a in audit),'changes':audit},ensure_ascii=False,indent=2)+'\n')
(D/'live-units-after-batch003.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n');print('VERIFIED',len(audit),'TOTAL',len(live),'TRANSLATED',sum(u['translated'] for u in live),flush=True)
