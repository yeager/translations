import json,re
from pathlib import Path
import requests
D=Path(__file__).parent;p=Path.home()/'.config/l10n/transifex.env';env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if '=' in x and not x.startswith('#')}
base='https://rest.api.transifex.com/resource_translations';H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
rows=json.loads((D/'live.json').read_text());ordered=sorted(rows,key=lambda x:x['appearance_order']);old={}
for f in Path('translations-ha164/Transifex/2026-12-09').glob('ampache-batch*-review.json'):
 for x in json.loads(f.read_text()):old[x['id']]=x
new=[u for u in ordered if u['id'] not in old]
T={
63:('Nedladdningen av %1$s av %2$s från %3$s är klar.','Bevarar verkstitel, artist och tjänst som separata platshållare.'),
64:('Varning: filerna är inte alla i FLAC-format eller alla i MP3-format (%s). De kanske inte spelas upp korrekt, så du kan behöva hämta albumet igen.','Förklarar formatblandningen och använder hämtning konsekvent.'),
65:('Albumet visas i ditt bibliotek efter nästa kataloguppdatering och tas då bort från önskelistan.','Beskriver båda följderna av nästa kataloguppdatering.'),
66:('Album på önskelistan har hämtats: %s','Kort notis; bevarar albumnamnet.'),
67:('Nedladdningen av %1$s av %2$s från %3$s slutfördes inte.','Samma ordning och betydelse som motsvarande slutförandemeddelande.'),
68:('Det gick inte att hämta albumet från önskelistan: %s','Naturlig felnotis.'),
69:('Ingen komplett kopia av %1$s av %2$s hittades på %3$s.','Bevarar release, artist och söktjänst.'),
70:('Albumet på önskelistan hittades inte: %s','Kort felnotis.'),
71:('Öppna %s för att lägga till albumet på önskelistan igen:','Bevarar kolon som introducerar länken.'),
72:({'one':'Genomsökningen av dina favoritartister lade till %d saknat album på önskelistan.','other':'Genomsökningen av dina favoritartister lade till %d saknade album på önskelistan.'},'Särskiljer singular- och pluralformen korrekt.'),
73:('Och %d till.','Kort fortsättningsnotis.'),
74:('Saknade album hittades bland dina favoritartister','Kort notisrubrik.'),
}
review=[];token=lambda s:sorted(re.findall(r'%(?:\d+\$)?[sd]|%%',s))
for j in range(63,75):
 u=new[j];srcs=u.get('source') or {};befores=u.get('translation') or {};target,reason=T[j]
 if befores:raise RuntimeError(f'not empty: {j}: {befores!r}')
 targets=target if isinstance(target,dict) else {k:target for k in srcs}
 for form,src in srcs.items():
  if token(src)!=token(targets.get(form,'')):raise ValueError(f'placeholder mismatch {j}/{form}: {src!r} -> {targets.get(form)!r}')
 rec={'id':u['id'],'resource':u['resource'],'order':u['appearance_order'],'new_index':j,'source':srcs,'context':u.get('context') or '', 'target_before':befores,'target_after':targets,'decision':'translate','reason':reason}
 q=requests.get(base+'/'+u['id'],headers=H,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes']
 if (attrs.get('strings') or {})!=befores:raise RuntimeError(f'live target changed at {u["appearance_order"]}')
 payload={'data':{'type':'resource_translations','id':u['id'],'attributes':{'strings':targets}}};q=requests.patch(base+'/'+u['id'],headers=H,json=payload,timeout=60);q.raise_for_status()
 q=requests.get(base+'/'+u['id'],headers=H,timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=targets:raise RuntimeError(f'readback mismatch: {got!r} != {targets!r}')
 rec['api_readback']=True;rec['reviewed_flag_after']=a.get('reviewed',False);u['translation']=got;u['reviewed']=a.get('reviewed',False);u['proofread']=a.get('proofread',False);u['finalized']=a.get('finalized',False);review.append(rec)
(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'review-new-063-074.json').write_text(json.dumps({'project':'Ampache','resource':'messagespot','language':'sv_SE','batch':'104 previously untranslated rows; new indices 63–74 reviewed','rows_reviewed':len(review),'rows_api_readback_verified':len(review),'changes':len(review),'reviewer_flags_set':False,'rows':review},ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(review),'API writes',len(review),'readback verified',sum(x['api_readback'] for x in review))
