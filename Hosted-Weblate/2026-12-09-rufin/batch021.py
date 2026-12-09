import json,re,urllib.request
from pathlib import Path
D=Path(__file__).parent;rows=json.loads((D/'live-units.json').read_text());T={2001:['{title} och {count} låt till','{title} och {count} låtar till'],2002:['{title} och {count} till'],2003:['{year}-talet'],2004:['Rufin har installerats på datorn.\n\nKlicka på Slutför för att avsluta installationen.'],2005:['Rufin är en inbyggd musikspelare för Jellyfin-, Navidrome-/OpenSubsonic-, Plex- och Emby-servrar samt lokala mappar, WebDAV (inklusive direkt inloggning i Nextcloud-webbläsaren), Samba och NAS-delningar.\n\nRufin installeras på datorn.\n\nKlicka på Nästa för att fortsätta.'],2006:['Det gick inte att ta bort de befintliga Rufin-filerna. Stäng Rufin och försök igen.'],2007:['Välj en separat installationsmapp.'],2008:['Stäng {app_name} och försök installera igen.'],2009:['Stäng {app_name} och försök avinstallera igen.'],2010:['Slutför Rufin-installationen'],2011:['Skapa genväg på skrivbordet'],2012:['Ta bort cache för {app_name}'],2013:['Installationen kunde inte slutföras. Försök igen.'],2014:['Det automatiska uppdateringsalternativet för {app_name} är ogiltigt.'],2015:['Välkommen till Rufin-installationen']}
sel=[r for r in rows if 2001<=r['position']<=2015]
if len(sel)!=15:raise ValueError('incomplete')
for r in sel:
 s=r['source'];t=T[r['position']];ph=lambda v:sorted(re.findall(r'\{[^{}]*\}|%(?:\d+\$)?[a-zA-Z]|%%',v))
 if len(s)!=len(t):raise ValueError(('plural',r['position'],len(s),len(t)))
 for ss,tt in zip(s,t):
  if ph(ss)!=ph(tt):raise ValueError(('placeholder',r['position'],ph(ss),ph(tt)))
cfg=Path('/home/yeager/.config/l10n/hosted-weblate.env').read_text().splitlines();token=next(x.split('=',1)[1].strip() for x in cfg if x.startswith('HOSTED_WEBLATE_TOKEN='))
def call(method,url,payload=None):
 data=None if payload is None else json.dumps(payload,ensure_ascii=False).encode();q=urllib.request.Request(url,data=data,method=method,headers={'Authorization':'Token '+token,'Accept':'application/json','Content-Type':'application/json'});return json.load(urllib.request.urlopen(q,timeout=60))
for r in sel:call('PATCH',r['url'],{'target':T[r['position']],'state':20})
print('SAVED',len(sel),flush=True)
live=[];url='https://hosted.weblate.org/api/translations/rufin/app/sv/units/?page_size=100'
while url:
 p=call('GET',url);live.extend(p['results']);url=p['next']
byid={u['id']:u for u in live};audit=[]
for r in sel:
 u=byid[r['id']];ok=u['target']==T[r['position']] and u['state']==20 and not u['fuzzy'];audit.append({'position':r['position'],'id':r['id'],'source':r['source'],'target':u['target'],'api_readback':ok})
 if not ok:raise RuntimeError(f'readback {r["position"]}')
(D/'batch-021-review.json').write_text(json.dumps({'project':'Rufin','component':'app','language':'sv','positions':'2001-2015','reviewed':15,'updated':15,'read_back':sum(a['api_readback'] for a in audit),'changes':audit},ensure_ascii=False,indent=2)+'\n');(D/'live-units-final.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n');print('VERIFIED',len(audit),'TOTAL',len(live),'TRANSLATED',sum(u['translated'] for u in live),'FUZZY',sum(u['fuzzy'] for u in live),flush=True)
