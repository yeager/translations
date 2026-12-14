import json,re
from pathlib import Path
import requests
D=Path(__file__).parent;p=Path.home()/'.config/l10n/transifex.env'
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if '=' in x and not x.startswith('#')}
base='https://rest.api.transifex.com/resource_translations';H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
rows=json.loads((D/'live.json').read_text());ordered=sorted(rows,key=lambda x:x['appearance_order']);old={}
for f in Path('translations-ha164/Transifex/2026-12-09').glob('ampache-batch*-review.json'):
 for x in json.loads(f.read_text()):old[x['id']]=x
new=[u for u in ordered if u['id'] not in old]
T={
28:({'one':'%d önskat album som redan finns i biblioteket hoppades över','other':'%d önskade album som redan finns i biblioteket hoppades över'},'Status för album som redan finns i biblioteket och därför hoppas över.'),
29:('Inga nedladdningsförsök har gjorts ännu','Tydlig statusmening.'),30:('ID','Etablerad förkortning.'),31:('Detalj','Kort kolumnrubrik.'),32:('Aktivera `wanted` i konfigurationen för att söka','Behåller konfigurationsnyckeln exakt.'),33:('Användaren %s hittades inte','Behåller användarplatshållaren.'),34:('Antal genomsökta artister: %d','Svensk statusetikett och numerisk platshållare.'),35:('Antal tillagda album: %d','Svensk statusetikett.'),
36:('Hoppa över önskade album som redan finns i biblioteket','Formulering för inställning/åtgärd.'),37:('Hoppa över önskade album som redan finns i biblioteket','Kompakt inställningstext.'),38:('Visa de senaste nedladdningsförsöken','Naturlig UI-instruktion.'),39:('Visa de 20 senaste nedladdningsförsöken','Bevarar kvantifieringen.'),40:('Lägg till och godkänn saknade album från favoritartister. Inget söks efter eller laddas ned.','Förklarar att funktionen endast fyller önskelistan.'),41:('Begränsa genomsökningen till det här användarnamnet','Förtydligar kontoavgränsning.'),42:('Sök igenom alla användares favoritartister','Naturlig instruktion.'),43:('Sök igenom en användares favoritartister','Naturlig instruktion.'),44:('Lägger %d godkända album i kön trots att de aldrig har sökts efter','Wanted-album som aldrig tidigare genomsökts läggs i kön.'),}
review=[]
for j in range(28,45):
 u=new[j];src=(u.get('source') or {}).get('other','');before=(u.get('translation') or {}).get('other','');target,reason=T[j]
 if before:raise RuntimeError(f'not empty: {j}: {before!r}')
 source_forms=u.get('source') or {}
 before_forms=u.get('translation') or {}
 target_forms=target if isinstance(target,dict) else {k:target for k in source_forms}
 toks=lambda s:sorted(re.findall(r'%(?:\d+\$)?[sd]|%%',s))
 for form,source_text in source_forms.items():
  candidate=target_forms.get(form)
  if candidate is None or toks(source_text)!=toks(candidate):raise ValueError(f'placeholder mismatch {j}/{form}: {toks(source_text)} vs {toks(candidate or '')}')
 rec={'id':u['id'],'resource':u['resource'],'order':u['appearance_order'],'new_index':j,'source':src,'context':u.get('context') or '', 'target_before':before,'target_after':target_forms,'decision':'translate','reason':reason}
 q=requests.get(base+'/'+u['id'],headers=H,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes']
 if (attrs.get('strings') or {}) != before_forms:raise RuntimeError(f'live target changed at {u["appearance_order"]}: {attrs.get("strings")}')
 payload={'data':{'type':'resource_translations','id':u['id'],'attributes':{'strings':target_forms}}}
 q=requests.patch(base+'/'+u['id'],headers=H,json=payload,timeout=60);q.raise_for_status()
 q=requests.get(base+'/'+u['id'],headers=H,timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=target_forms:raise RuntimeError(f'readback mismatch: {got!r} != {target_forms!r}')
 rec['api_readback']=True;rec['reviewed_flag_after']=a.get('reviewed',False);u['translation']=got;u['reviewed']=a.get('reviewed',False);u['proofread']=a.get('proofread',False);u['finalized']=a.get('finalized',False);review.append(rec)
(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'review-new-028-044.json').write_text(json.dumps({'project':'Ampache','resource':'messagespot','language':'sv_SE','batch':'104 previously untranslated rows; new indices 28–44 reviewed','rows_reviewed':len(review),'rows_api_readback_verified':len(review),'changes':len(review),'reviewer_flags_set':False,'rows':review},ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(review),'API writes',len(review),'readback verified',sum(x['api_readback'] for x in review))
