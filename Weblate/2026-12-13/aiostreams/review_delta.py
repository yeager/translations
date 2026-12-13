import json,time
from pathlib import Path
import requests
B=Path('/home/yeager/Dokument/ChatGPT/Github/translations/Weblate/2026-12-13/aiostreams');rows=json.loads((B/'web-app-units.json').read_text())['results'];by={r['id']:r for r in rows}
e=dict(x.split('=',1) for x in Path('/home/yeager/.config/l10n/hosted-weblate.env').read_text().splitlines() if '=' in x);s=requests.Session();s.headers.update({'Authorization':'Token '+e['HOSTED_WEBLATE_TOKEN'],'Content-Type':'application/json'})
T={
232003822:'{0, plural, one {# eget märke} other {# egna märken}}',232003823:'{count, plural, one {# paket} other {# paket}}',232003824:'{n, plural, one {# märke} other {# märken}}',232003825:'{n, plural, one {# snabbfilter har lagts till} other {# snabbfilter har lagts till}}',232003826:'{name} har lagts till',232003827:'{name} har tagits bort från gemenskapswebbplatsen och är därför inaktiverat',232003828:'{own} och {packs}',232003829:'{source} · filen har ändrats',232003830:'{source} · version {next} har släppts',232003831:'En ny huvudversion kan förändra utseendet rejält.',232003832:'Tillagt',232003833:'Adress till en CSS-fil',232003834:'Tillämpas i den här ordningen, efter din egen CSS. Uppdateringar väntar tills du tillämpar dem.',232003835:'Märken från gemenskapen',232003836:'Bläddra i gemenskapen',232003837:'Gemenskapen, version {version}',232003838:'Det gick inte att lägga till. Försök igen om en stund.',232003839:'Det gick inte att hämta uppdateringen. Försök igen om en stund.',232003840:'Det gick inte att läsa CSS från adressen. Servern måste tillåta att andra webbplatser läser filen.',232003841:'CSS från gemenskapen',232003842:'CSS från gemenskapen eller en adress',232003843:'Länka snabbfilter som någon delar. De uppdateras när upphovspersonen ändrar dem.',232003844:'Inget här fungerar med den här appversionen ännu.',232003845:'Klistra in snabbfilter som JSON för att lägga till dem bland dina, eller klistra in adressen till ett paket för att länka det.',232003846:'Snabbfilter från gemenskapen',232003847:'Sök efter namn, sammanfattningar och upphovspersoner',232003848:'Se vad som har ändrats på gemenskapswebbplatsen',232003849:'Dela dina på gemenskapswebbplatsen',232003850:'Borttaget från gemenskapswebbplatsen',232003851:'Gemenskapswebbplatsen svarade inte. Försök igen om en stund.',232003852:'Gemenskapswebbplatsen har tagit bort det.',232003853:'Filen på den här adressen har ändrats sedan du lade till den.',232003854:'Det finns inga snabbfilter som appen kan läsa på den adressen.',232003855:'De här visas före filtren från paketen.',232003856:'Uppdatera',232003857:'Uppdatera {name} till version {version}?',232003858:'Använd {name}',232003859:'Använd den ändrade versionen av {name}?',232003860:'Dina snabbfilter',
233387393:'{value} %',233387394:'Lägg till ett typsnitt',233387395:'Lägger till ett eget .ttf- eller .otf-typsnitt bland typsnitten ovan.',233387396:'Ljusstyrka vid HDR-video',233387397:'Typsnittsfil',233387398:'Många tv-apparater visar undertexter i HDR-video mycket ljusare än bilden, så ljusstyrkan på dem sänks som standard.',233387399:'Endast .ttf- och .otf-typsnitt kan läggas till.',233387400:'Filen är inte ett typsnitt.',233387401:'Använd ett annat typsnitt.'}
updates=[]
for i,t in T.items():
 r=by[i]
 if r['state'] not in (0,10):raise SystemExit(f'not missing/fuzzy: {i} state {r["state"]}')
 updates.append({'id':i,'source':r['source'],'context':r.get('context'),'before':r['target'],'state_before':r['state'],'after':[t]})
for x in updates:
 q=s.patch(f'https://hosted.weblate.org/api/units/{x["id"]}/',json={'target':x['after'],'state':20,'fuzzy':False})
 if q.status_code not in (200,202):raise SystemExit(f'PATCH {x["id"]} {q.status_code} {q.text[:300]}')
 q=s.get(f'https://hosted.weblate.org/api/units/{x["id"]}/');q.raise_for_status();v=q.json()
 if v.get('target')!=x['after'] or v.get('state')!=20 or v.get('fuzzy'):raise SystemExit(f'readback {x["id"]}')
 x['readback']=v['target'];time.sleep(.12)
 if (len(updates))%10==0:
  (B/'web-app-delta-progress.json').write_text(json.dumps({'verified':len([z for z in updates if 'readback' in z]),'rows':updates},ensure_ascii=False,indent=2)+'\n')
(B/'web-app-delta-review.json').write_text(json.dumps({'reviewed':len(updates),'updated':len(updates),'readback_verified':len(updates),'rows':updates},ensure_ascii=False,indent=2)+'\n')
print('reviewed and verified',len(updates))
