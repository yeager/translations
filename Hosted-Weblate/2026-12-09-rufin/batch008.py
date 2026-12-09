import json,re,urllib.request
from pathlib import Path
D=Path(__file__).parent;rows=json.loads((D/'live-units.json').read_text());T={701:'Frekvens 302267 Hz',702:'Frekvensskala',703:'Frekvens',704:'Fredag',705:'Från {year}',706:'Full bas och diskant',707:'Full bas',708:'Full diskant',709:'Fullständigt läge',710:'Full',711:'Helskärmsspelare',712:'Helskärm',713:'Furigana',714:'Förstärkning 302267 dB',715:'Förstärkning',716:'Utan pauser',717:'Utan pauser',718:'Allmänt',719:'Geni',720:'Genre-radio',721:'Genre-spår',722:'Genre',723:'Genrer',724:'Skaffa en personlig nyckel',725:'Gå till album',726:'Gå till {artist}',727:'Gå till',728:'Google Cast',729:'Gradientens slut',730:'Gradientens början',731:'Grafik',732:'Grön',733:'Rutnätsmarkeringar',734:'Rutnätsavstånd',735:'Rutnät',736:'Rutnät',737:'Gruppera album efter mapp',738:'Gruppering',739:'Gäst-/offentlig åtkomst',740:'Halo',741:'Hörlursmodell',742:'Hörlurar',743:'Hört',744:'Höjd (%)',745:'Hjälp',746:'Högupplöst',747:'Dold',748:'Dölj efter',749:'Dölj reglage när de är inaktiva',750:'Dölj sidopanelen',751:'Mörkt läge med hög kontrast',752:'Ljust läge med hög kontrast',753:'Högpassfilter',754:'Hög hylla',755:'Markera raden när pekaren hålls över den',756:'Historik',757:'Håll och dra för att ändra storlek',758:'Håll ned någon av dessa för att blanda',759:'Håll ned för att ändra ordning',760:'Hemprofil',761:'På startsidan visas de första sex som innehåller spår',762:'Hem',763:'Blandningar på startsidan, en tryckning per blandning',764:'Startsida',765:'Värd',766:'Timme',767:'Timmar',768:'Så fungerar bitperfekt uppspelning',769:'Hz',770:'Om sidan inte läses in blockerar Libre.fm ditt IP-intervall eller din VPN',771:'Ignorera uppspelningsvolymen',772:'Bildfiler',773:'Bild',774:'Importera aktivitet',775:'Importera säkerhetskopia',776:'Importera spellista',777:'Importera förinställning',778:'Importera tema',779:'Importera',780:['Importerade {count} lyssningar','Importerade {count} lyssningar'],781:'Importerar filer till biblioteket och bevakar tillagda mappar efter ändringar.',782:'I stället för låttexten',783:'I spellista',784:'Inaktiv vid den här samplingsfrekvensen',785:'Ta med detaljerad diagnostik från Rufin',786:'Ta med systeminformation',787:'Öka',788:'Initialer',789:'Installera tillgängliga uppdateringar när Rufin startar',790:'Installerad',791:'Instrumental',792:'Integrationer',793:'Inbjudningslänk',794:'Bjud in',795:'Iroh-reläserver',796:'Objekt-ID',797:'Objektet är inte längre tillgängligt',798:'Objektmenyer',799:'Objekt',800:'Nivån är fast. Ställ in volymen på förstärkaren eller hörlurarna.'}
sel=[r for r in rows if 701<=r['position']<=800]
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
(D/'batch-008-review.json').write_text(json.dumps({'project':'Rufin','component':'app','language':'sv','positions':'701-800','reviewed':100,'updated':100,'read_back':sum(a['api_readback'] for a in audit),'changes':audit},ensure_ascii=False,indent=2)+'\n');(D/'live-units-after-batch008.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n');print('VERIFIED',len(audit),'TOTAL',len(live),'TRANSLATED',sum(u['translated'] for u in live),flush=True)
