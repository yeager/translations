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
45:('Det blev inte klart inom en vecka och avbröts.','Förklarar att den utdragna åtgärden avbröts efter tidsgränsen.'),
46:('En fil kunde inte hämtas (%s).','Behåller felorsakens platshållare.'),
47:('Väntar på att MusicBrainz ska ange antalet spår','Naturlig statusfras; produktnamnet behålls.'),
48:('Söker efter ”%s”','Svenska citattecken runt söktexten.'),
49:('Hittades av ”%1$s”: %2$s från %3$s, %4$s','Bevarar alla positionsbundna platshållare och återger sökresultatets källa.'),
50:('Sökning utförd: %s','Kort statusetikett med oförändrad platshållare.'),
51:('Soulseek avvisade några av filerna, så albumet skulle bli ofullständigt.','Bevarar orsak och följd.'),
52:('%1$d svar, %2$d ljudmappar, %3$d utan FLAC eller MP3, %4$d med namn som inte innehåller ”%5$s”, %6$d med fel antal spår%7$s%8$s','Bevarar samtliga åtta formatplatshållare; FLAC och MP3 skrivs som formatnamn.'),
53:(' (förväntat %s)','Fragment som följer ett antal; inledande blanksteg bevaras.'),
54:(', till exempel %s','Fragment med inledande komma och blanksteg bevarade.'),
55:('Varken FLAC eller MP3','Kort orsaksetikett.'),
56:('Fel antal spår','Kort orsaksetikett.'),
57:('För få filer för ett album','Kort orsaksetikett.'),
58:('Namnet stämmer inte','Kort orsaksetikett.'),
59:('%d filer, lika många som utgåvan har','Återger jämförelse mellan filantal och utgåvans spår.'),
60:('%1$d filer, nästan lika många som utgåvans %2$d spår','Bevarar positionsplatshållarna.'),
61:('%d filer, utgåvans spårantal är okänt','Kort status med oförändrad platshållare.'),
62:('Verifiera e-postadressen genom att öppna länken nedan för att börja använda kontot:','Tydlig instruktion; bibehåller kolon som introducerar länken.'),
}
review=[];token=lambda s:sorted(re.findall(r'%(?:\d+\$)?[sd]|%%',s))
for j in range(45,63):
 u=new[j];srcs=u.get('source') or {};befores=u.get('translation') or {};target,reason=T[j]
 if befores:raise RuntimeError(f'not empty: {j}: {befores!r}')
 targets={form:target for form in srcs}
 for form,src in srcs.items():
  if token(src)!=token(target):raise ValueError(f'placeholder mismatch {j}/{form}: {src!r} -> {target!r}')
 rec={'id':u['id'],'resource':u['resource'],'order':u['appearance_order'],'new_index':j,'source':srcs,'context':u.get('context') or '', 'target_before':befores,'target_after':targets,'decision':'translate','reason':reason}
 q=requests.get(base+'/'+u['id'],headers=H,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes']
 if (attrs.get('strings') or {})!=befores:raise RuntimeError(f'live target changed at {u["appearance_order"]}')
 payload={'data':{'type':'resource_translations','id':u['id'],'attributes':{'strings':targets}}};q=requests.patch(base+'/'+u['id'],headers=H,json=payload,timeout=60);q.raise_for_status()
 q=requests.get(base+'/'+u['id'],headers=H,timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=targets:raise RuntimeError(f'readback mismatch: {got!r} != {targets!r}')
 rec['api_readback']=True;rec['reviewed_flag_after']=a.get('reviewed',False);u['translation']=got;u['reviewed']=a.get('reviewed',False);u['proofread']=a.get('proofread',False);u['finalized']=a.get('finalized',False);review.append(rec)
(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'review-new-045-062.json').write_text(json.dumps({'project':'Ampache','resource':'messagespot','language':'sv_SE','batch':'104 previously untranslated rows; new indices 45–62 reviewed','rows_reviewed':len(review),'rows_api_readback_verified':len(review),'changes':len(review),'reviewer_flags_set':False,'rows':review},ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(review),'API writes',len(review),'readback verified',sum(x['api_readback'] for x in review))
