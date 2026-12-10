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
75:('Hämta godkända album från önskelistan via en slskd-server, nätverksdemonen för Soulseek','Beskriver både tjänsten och vad slskd är.'),
76:('Sök efter och hämta godkända album på önskelistan med slskd','Bevarar verktygsnamnet och båda åtgärderna.'),
77:('Hoppa över album som redan finns i biblioteket, sök sedan och följ nedladdningarna (körs med cron)','Förklarar ägda album i bibliotekstermer och bevarar cron som schemaläggare.'),
78:('Sök efter alla album som väntar','Kort åtgärdstext.'),
79:('Högsta antal slskd-sökningar per körning, 0 betyder obegränsat','Gör gränsvärdet tydligt.'),
80:('Kontrollerade: %d','Statusrubrik med tal.'),
81:('Slutförda: %d','Statusrubrik med tal.'),
82:('Misslyckade: %d','Statusrubrik med tal.'),
83:('Hittades inte: %d','Statusrubrik med tal.'),
84:({'one':'%d album återstår till nästa körning','other':'%d album återstår till nästa körning'},'Samma naturliga verb fungerar för singular och plural.'),
85:('Visa hur slskd-resultat för ett album bedöms utan att hämta något','Förklarar att funktionen endast gör en bedömning.'),
86:('Visa alla mappar som slskd hittade och varför de används eller inte','Återger diagnostikens innehåll.'),
87:('Bedöm även antalet spår','Kort tillägg till bedömningen.'),
88:('Artistnamn','Etablerad metadataetikett.'),
89:('MusicBrainz-utgåvegruppens ID används för att bedöma mappar utifrån antalet spår','Behåller produktnamnet och förklarar hur ID:t används.'),
90:('Söktext som skickas till slskd i stället för artist och album','Förklarar vad den manuella söktexten ersätter.'),
91:('Använd slskd-inställningarna för det här användarnamnet','Bevarar inställningskopplingen.'),
92:('Högsta antal mappar som visas, 0 betyder alla','Tydlig maxgräns.'),
93:('Ange slskd-URL och API-nyckel först','Kort instruktion.'),
94:('Används','Kort statuskolumn.'),
95:('Bedömning','Tydlig kolumnrubrik.'),
96:('slskd-URL','Bevarar tekniskt fältnamn.'),
97:('slskd-API-nyckel','Svensk sammansättning; bevarar produktnamnet.'),
98:('Föredra FLAC med slskd','Kort inställningsetikett.'),
99:('Hämtar','Kort pågående status.'),
100:('Hittades inte','Kort resultatstatus.'),
101:('hoppades över','Kort resultatstatus i gemen, i linje med källan.'),
102:('godkändes','Kort resultatstatus i gemen, i linje med källan.'),
103:('Aviseringsmetod för önskelistan','Kort inställningsetikett.'),
}
review=[];token=lambda s:sorted(re.findall(r'%(?:\d+\$)?[sd]|%%',s))
for j in range(75,104):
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
(D/'review-new-075-103.json').write_text(json.dumps({'project':'Ampache','resource':'messagespot','language':'sv_SE','batch':'104 previously untranslated rows; new indices 75–103 reviewed','rows_reviewed':len(review),'rows_api_readback_verified':len(review),'changes':len(review),'reviewer_flags_set':False,'rows':review},ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(review),'API writes',len(review),'readback verified',sum(x['api_readback'] for x in review))
