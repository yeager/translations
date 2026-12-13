#!/usr/bin/env python3
import json, os, re, sys, time
from pathlib import Path
import requests
BASE=Path('/home/yeager/Dokument/ChatGPT/Github/translations/Weblate/2026-12-13/afinity')
env={}
for line in Path('/home/yeager/.config/l10n/hosted-weblate.env').read_text().splitlines():
 if '=' in line:
  k,v=line.split('=',1);env[k]=v
TOKEN=env['HOSTED_WEBLATE_TOKEN']
URL='https://hosted.weblate.org/api/units/{}/'
s=requests.Session();s.headers.update({'Authorization':'Token '+TOKEN,'Content-Type':'application/json'})
rows=json.loads((BASE/'afinity-units-current.json').read_text())['results']
# adjudicated translations selected for this explicitly reviewed batch
translations={
231259722:'KONTROLLER',231259723:'Hoppa tillbaka',231259725:'Spola tillbaka efter paus',231259726:'Skaka för att förlänga insomningstimern',231259727:'Insomningstimer vid läggdags',231259728:'Startar automatiskt en insomningstimer när en ljudbok spelas upp under dessa tider',231259731:'Timerns längd',231259732:'Spola tillbaka 1 minut när uppspelningen stoppas',231259733:'Så att du kan fortsätta där du var innan du somnade',231259734:'%1$d min',231259735:'1 kapitel',231259736:'1 avsnitt',231259737:'Ta bort %1$d minuter',231259738:'Lägg till %1$d minuter',231259739:'Stoppa ett kapitel tidigare',231259740:'Stoppa ett kapitel senare',
231300466:'Ta bort från Fortsätt lyssna',231300467:'Dölj serien',231300468:'Borttagen från Fortsätt lyssna',231300469:'Serien dold från Fortsätt med serien',231300470:'Det gick inte att uppdatera Fortsätt lyssna',
231300472:'AFinity-återblick %1$d',231300475:'%1$d timme. Återupplev året.',231300476:'Tryck på spela upp',231300477:'Dölj till nästa år',231300478:'AUDIOBOOKSHELF',231300479:'Ditt %1$d',231300480:'i återblick',231300481:'%1$d timme med berättelser',231300482:'%1$d bok',231300483:'Ett år i dina öron. Nu spelar vi upp årets höjdpunkter.',231300484:'Starta min återblick',231300485:'TID VÄL ANVÄND',231300486:'I år tryckte du på spela upp i minst',231300488:'%1$d dag',231300489:'%1$d timme',231300490:'%1$s session',231300491:'%1$s utan avbrott',231300493:'%1$dh',231300494:'DITT ÅR, MÅNAD FÖR MÅNAD',231300495:'Topp: %1$s',231300496:'%1$d%% av ditt år',231300497:'%1$s kom tvåa · %2$s',231300498:'BÖCKER MED DEN RÖSTEN',231300499:'DIN RYTM',231300500:'Du lyssnade den %1$s.',231300501:'%1$d dag',231300502:'En ruta i veckan',231300503:'mindre',231300504:'mer',231300505:'dagar i rad',231300506:'din längsta svit',231300507:'av året i %1$s och %2$s',231300508:'av året i %1$s',231300509:'en genomsnittlig lyssningsdag',231300510:'den %1$s, din längsta dag',231300511:'DIN BLANDNING',231300512:'Mest berättelser,\nmed lite prat.',231300513:'Mest prat,\nmed lite berättelser.',231300514:'Ljudböcker',231300516:'%1$d%%',231300517:'DIN FRÄMSTA FÖRFATTARE',231300518:'Hälften av året tillhörde',231300519:'Större delen av året tillhörde',231300520:'Du återvände gång på gång till',231300521:'%1$s tillsammans',231300522:'OCH PÅ REPEAT',231300523:'RÖSTEN I DITT ÖRA',231300524:'En röst höll dig sällskap mer än alla andra.',231300525:'läste för dig i %1$s i år.',231300526:'DIN MARATONMÅNAD',231300527:'%1$s fick dig\nfast.',231300528:'Det blir ungefär %1$s om dagen under en hel månad.',231300529:'LÄNGSTA AVSLUTNING',231300530:'Du gick hela\nvägen.',231300532:'%1$s lång',231300533:'Avslutad %1$s',231300534:'DINA FRÄMSTA HYLLOR',231300535:'Berättelserna\ndu sökte upp.',231300536:'Det var ditt %1$d.',231300537:'MITT %1$d',231300538:'med berättelser',231300539:'%1$s · %2$s',231300540:'Längsta avslutning · %1$s',231300541:'FRÄMSTA FÖRFATTARE',231300542:'FRÄMSTA RÖST',231300543:'BÖCKER',231300544:'%1$d · %2$d avslutade',231300545:'MARATONMÅNAD',231300548:'Sparad i Bilder/AFinity',231300549:'Det gick inte att spara bilden',231300550:'Titta igen',231300551:'Det gick inte att skapa bilden',231300552:'Inget att återblicka på ännu',231300553:'Lyssna på något i Audiobookshelf så fylls din AFinity-återblick för %1$d.',231300554:'Det gick inte att läsa in återblicken',
231564796:'Uppspelningshistorik',231564797:'Kom ihåg vad jag spelar upp',231564798:'Sparas på den här enheten för din AFinity-återblick',231564799:'Synka uppspelningshistoriken med mitt konto',231564800:'Sparas på ditt Jellyfin-konto så att andra enheter och ominstallationer kan visa historiken. Serveradministratörer kan läsa den.',231564801:'Rensa uppspelningshistoriken',231564802:'Radera det som spelats in för det här kontot på den här enheten',231564803:'Rensa uppspelningshistoriken?',231564804:'Allt som spelats in för kontot raderas från den här enheten och från kopian som synkroniserats med ditt konto. Det tas även bort från din AFinity-återblick.',231564805:'Spela upp något på %1$s så fylls din AFinity-återblick för %2$d.',231564806:'%1$d avsnitt',231564807:'%1$d film',231564808:'%1$d låt',231564809:'Minst %1$s fördelat över %2$s. Nu spelar vi upp årets höjdpunkter.',231564810:'Beräknat sedan %1$s',
}
# fetch current 0-state rows of requested set, enforce source parity, placeholders
byid={r['id']:r for r in rows}
updates=[]
for i,t in translations.items():
 r=byid.get(i)
 if not r: raise SystemExit(f'missing id {i}')
 if r['state']!=0: raise SystemExit(f'not unreviewed: {i} state={r["state"]}')
 src=r['source'][0]
 if any(r.get('target',[])): raise SystemExit(f'already translated: {i}')
 a=sorted(re.findall(r'%(?:\d+\$)?[sd]|%%',src));b=sorted(re.findall(r'%(?:\d+\$)?[sd]|%%',t))
 if any(sorted(re.findall(r'%(?:\d+\$)?[sd]|%%',ss))!=sorted(re.findall(r'%(?:\d+\$)?[sd]|%%',t)) for ss in r['source']): raise SystemExit(f'placeholder mismatch {i}')
 if any(('\n' in ss)!= ('\n' in t) for ss in r['source']): raise SystemExit(f'newline mismatch {i}')
 updates.append({'id':i,'source':r['source'],'context':r.get('context'),'before':r.get('target'),'after':[t]*len(r['source']),'reviewed':True})
for start in range(0,len(updates),10):
 for x in updates[start:start+10]:
  r=s.patch(URL.format(x['id']),json={'target':x['after'],'state':20,'fuzzy':False})
  if r.status_code not in (200,202): raise SystemExit(f'PATCH failed {x["id"]}: {r.status_code} {r.text[:300]}')
  time.sleep(.15)
 # read back entire subbatch
 for x in updates[start:start+10]:
  r=s.get(URL.format(x['id']));r.raise_for_status();d=r.json()
  if d.get('target')!=x['after'] or d.get('state')!=20 or d.get('fuzzy'): raise SystemExit(f'readback mismatch {x["id"]}: {d.get("target")} state {d.get("state")}')
report={'project':'AFinity','component':'afinity','reviewed_rows':len(updates),'api_updates':len(updates),'readback_verified':len(updates),'rows':updates}
out=BASE/'afinity-api-review-2026-12-13-batch2.json'
out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'updated':len(updates),'readback_verified':len(updates),'artifact':str(out)},ensure_ascii=False))
