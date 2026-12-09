import json,re,urllib.request
from pathlib import Path
D=Path(__file__).parent;rows=json.loads((D/'live-units.json').read_text());T={501:'Detalj',502:'Detaljer',503:'Utvecklare',504:'Enheten har godkänts',505:'Enhetsinbjudan',506:'Enhetsnamn',507:'Enhet',508:'Diagnostikloggen har sparats',509:'Diagnostiklogg',510:'Direkt',511:'Inaktivera batterioptimering',512:'Inaktivera privat läge',513:'Inaktiverad',514:'Skivnummer',515:'Skivundertitel',516:'Skiva {number}',517:'Skiva',518:'Ignorera ändringarna?',519:'Ignorera',520:'Diskografi',521:'Koppla från Rufin?',522:'Koppla från den här enheten',523:'Koppla från den här enheten?',524:'Koppla från',525:'Discord Rich Presence',526:'Discord-åtkomst i Flatpak',527:'Stäng',528:'Skärm',529:'Kryptera inte',530:['Vill du tillämpa metadatändringar på {count} spår?','Vill du tillämpa metadatändringar på {count} spår?'],531:'Vill du använda den befintliga konfigurationen?',532:'Dolby Digital Plus',533:'Dolby Digital',534:'Skapa inte dubbletter',535:'Donera',536:'Klart',537:'Ladda ned automatiskt',538:'Nedladdningsmapp',539:'Ladda ned vid behov',540:'Nedladdningskö',541:'Ladda ned via mobildata',542:'Nedladdning köad',543:'Nedladdningen har startat',544:'Ladda ned',545:'Nedladdad',546:'Hämtar japansk ordbok …',547:'Hämtar bildmaterial … {count} kontrollerade',548:'Hämtar låttexter … {count} kontrollerade',549:'Hämtar',550:'Nedladdningar',551:'Dra linjalen eller välj en linje när den börjar',552:'Dra till en mapp',553:'Dra för att ändra ordning',554:'Duplicera förinställning',555:'Duplicera',556:'Varaktighet',557:'Dynamisk bakgrund',558:'Dynamisk',559:'EBU R128-analys',560:'Referensnivå för EBU R128',561:'EBU R128',562:'EP',563:'EP-skivor',564:'ERB',565:'Varje spår spelas upp i sin helhet',566:'Varje ändrat betyg skrivs också till taggarna i filen',567:'Tidigare',568:'Redigera låttext',569:'Redigera smart spellista',570:'Redigera källa',571:'Redigera station',572:'Redigera låttext',573:'Redigera metadata',574:'Redigera sparat filter',575:'Redigera tema',576:'Redigera',577:'Redigerar',578:'Bädda in i spåret',579:'Emby Connect',580:'Emby',581:'Aktivera styrenhet',582:'Aktivera EBU R128-analys?',583:'Aktivera Rufin Connect',584:'Aktivera automatiska säkerhetskopior',585:'Aktivera bakgrundsbild',586:'Aktivera cachning av låttexter',587:'Aktivera delvisa stjärnbetyg',588:'Aktivera privat läge',589:'Aktivera',590:'Kodningstoppnivå',591:'Kodning',592:'Kryptera säkerhetskopior',593:'Slutet av det här spåret',594:'Avsluta rummet',595:'Avsluta rummet?',596:'Avsluta',597:'Avslutades utan avstängning',598:'Slutar ungefär {time}',599:'Ange ett namn och en URL.',600:'Ange ett namn och serverns URL.'}
sel=[r for r in rows if 501<=r['position']<=600]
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
(D/'batch-006-review.json').write_text(json.dumps({'project':'Rufin','component':'app','language':'sv','positions':'501-600','reviewed':100,'updated':100,'read_back':sum(a['api_readback'] for a in audit),'changes':audit},ensure_ascii=False,indent=2)+'\n');(D/'live-units-after-batch006.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n');print('VERIFIED',len(audit),'TOTAL',len(live),'TRANSLATED',sum(u['translated'] for u in live),flush=True)
