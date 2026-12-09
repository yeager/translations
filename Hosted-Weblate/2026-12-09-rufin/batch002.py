import json,re,urllib.request
from pathlib import Path
D=Path(__file__).parent; rows=json.loads((D/'live-units.json').read_text());T={
101:'Lägg till en musikmapp',102:'Lägg till en musikkälla för att börja lyssna.',103:'Lägg till en ny källa',104:'Lägg till en källa för att konfigurera nedladdningar.',105:'Lägg till en titel',106:'Lägg till band',107:'Lägg till aktuellt spår',108:'Lägg till mapp',109:'Lägg till grupp',110:'Lägg till bild',111:'Lägg till musik',112:'Lägg till regel',113:'Lägg till server',114:'Lägg till dem från startprogrammets lista över widgetar',115:'Lägg till i favoriter',116:'Lägg till på startskärmen',117:'Lägg till i spellistan',118:'Lägg till bland sparade',119:'Lägg till i mapp',120:'Lägg till i biblioteket',121:'Lägg till bland sparade {saved_on}',122:'Lägg till spår när färre än så här många återstår',123:'Lägg till upp till 50 låtar åt gången och rösta om att hoppa över. Välj Fler om du vill fråga värden.',124:'Lägg till',125:'Tillagd av {name}',126:'Tillagd i',127:'Tillagd',128:'Avancerat',129:'Albumartister',130:'Sortering efter albumartist',131:'Albumartist',132:'Albumartister',133:'Albumomslag',134:'Albumdetaljer',135:'Albumförstärkning',136:'Albumtoppnivå',137:'Albumradio',138:'Albumsortering',139:'Albumtitel',140:'Albumspår',141:'Albumet är inte tillgängligt',142:'Album',143:'Album',144:'Justering',145:'All musik',146:'Alla spellistor',147:'Allpassfilter',148:'Hela tiden',149:'Alla',150:'Tillåt nedladdning',151:'Tillåt permanent borttagning av spår',152:'Tillåt fjärranslutningar',153:'Tillåt',154:'Finns redan i ditt bibliotek',155:'Även albumtyper och taggförslag',156:'Ändrad',157:'Alternativa adresser',158:'Varannan rad i annan färg',159:'Anonym (WebDAV/SMB)',160:'Anonym',161:'När som helst',162:'Vilken som helst',163:'Var som helst',164:'Var som helst via din egen reläserver',165:'Genvägar via appikonen',166:'Appikon',167:'Appinställningar',168:'apptema',169:'Utseende',170:'Förekommer på',171:'Appnamn',172:'Gäller separat för sidopanelen och helskärmsläget',173:'Verkställ',174:'Godkänn inloggningen i webbläsaren',175:'Godkänna den här enheten?',176:'Godkänn',177:'April {year}',178:'Artistalbum',179:'Artistdetaljer',180:'Artistbilder',181:'Artistnamn',182:'Artistbilder, omslag och taggar från MusicBrainz, Last.fm och Wikidata',183:'Artistradio',184:'Artistsortering',185:'Artistspår',186:'Artisten är inte tillgänglig',187:'Artist',188:'Artister',189:'Det går inte längre att redigera bildmaterial',190:'Bildmaterial valt',191:'Lagring av bildmaterial',192:'Bildmaterial',193:'Stigande',194:'Frågades i den här ordningen.',195:'Ljudeffekter',196:'Tona ljudet vid uppspelning/paus',197:'Ljudfingeravtryck',198:'Ljudutgången misslyckades',199:'Ljudutgång',200:'Ljudbehandling är avstängd vid bitperfekt uppspelning'}
sel=[r for r in rows if 101<=r['position']<=200]
if len(sel)!=100:raise ValueError('incomplete batch')
for r in sel:
 s=r['source'][0];t=T[r['position']]
 ph=lambda v:sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[a-zA-Z]|%%',v))
 if ph(s)!=ph(t):raise ValueError(f"placeholder mismatch {r['position']}")
cfg=Path('/home/yeager/.config/l10n/hosted-weblate.env').read_text().splitlines();token=next(x.split('=',1)[1].strip() for x in cfg if x.startswith('HOSTED_WEBLATE_TOKEN='))
def call(method,url,payload=None):
 data=None if payload is None else json.dumps(payload,ensure_ascii=False).encode();q=urllib.request.Request(url,data=data,method=method,headers={'Authorization':'Token '+token,'Accept':'application/json','Content-Type':'application/json'});return json.load(urllib.request.urlopen(q,timeout=60))
for r in sel:call('PATCH',r['url'],{'target':[T[r['position']]],'state':20})
print('SAVED',len(sel),flush=True)
# single paginated live readback
live=[];url='https://hosted.weblate.org/api/translations/rufin/app/sv/units/?page_size=100'
while url:
 p=call('GET',url);live.extend(p['results']);url=p['next']
byid={u['id']:u for u in live};audit=[]
for r in sel:
 u=byid[r['id']];ok=u['target']==[T[r['position']]] and u['state']==20 and not u['fuzzy'];audit.append({'position':r['position'],'id':r['id'],'source':r['source'],'target':u['target'],'api_readback':ok})
 if not ok:raise RuntimeError(f"readback failed {r['position']}")
(D/'batch-002-review.json').write_text(json.dumps({'project':'Rufin','component':'app','language':'sv','positions':'101-200','reviewed':100,'updated':100,'read_back':sum(a['api_readback'] for a in audit),'changes':audit},ensure_ascii=False,indent=2)+'\n')
(D/'live-units-after-batch002.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
print('VERIFIED',len(audit),'TOTAL',len(live),'TRANSLATED',sum(u['translated'] for u in live),flush=True)
