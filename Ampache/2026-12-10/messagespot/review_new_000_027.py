import json
from pathlib import Path
import requests
D=Path(__file__).parent
p=Path.home()/'.config/l10n/transifex.env'
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if '=' in x and not x.startswith('#')}
base='https://rest.api.transifex.com/resource_translations'
H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
rows=json.loads((D/'live.json').read_text()); ordered=sorted(rows,key=lambda x:x['appearance_order'])
old={}
for f in Path('translations-ha164/Transifex/2026-12-09').glob('ampache-batch*-review.json'):
 for x in json.loads(f.read_text()):old[x['id']]=x
new=[u for u in ordered if u['id'] not in old]
translations={
0:('Anslut till %s','Behåll platshållaren och använd etablerad svensk anslutningsfras.'),
1:('E-post','Etablerad svensk term för kontaktuppgifter.'),
2:('Privat meddelande och e-post','Återger båda kontaktvägarna med svensk interpunktion.'),
3:('Den som laddade upp filen får redigera dess taggar utan att vara innehållsansvarig. Hen kan bara koppla den till en artist och ett album som hen själv har lagt in och kan aldrig lämna över den till ett annat konto.','Bevarar begränsningen att uppladdaren får ändra taggar men inte överföra ägarskap.'),
4:('Inget att hämta','Kort statusmeddelande.'),
5:('Den här filen är inaktiverad','Naturlig statusfras.'),
6:('Fel: appnyckel, apphemlighet och Dropbox-kod krävs för Dropbox-kataloger','Svenska sammansättningar; behåller produktnamnet Dropbox.'),
7:('Dropbox svarade inte: %s','Behåller felorsakens platshållare.'),
8:('Dropbox-appens mapp innehåller ingen mapp %s','Klargör att mappen finns i Dropbox-appens mapp.'),
9:('Dropbox godkände inte koden: %s','Naturlig svensk feltext.'),
10:('Skapa en app med %s och %s på %s','Instruktion med oförändrade platshållare.'),
11:('Lägg musiken i %s i Dropbox. Sökvägen nedan är en mapp inuti den.','Delar upp instruktionen för begriplighet; pronomen syftar på Dropbox-mappen.'),
12:('appnamn','Fältnamn.'),
13:('Markera %s och %s på fliken %s och klicka sedan på %s','Bevarar ordningsföljd och alla fyra platshållare.'),
14:('Kopiera appnyckeln och apphemligheten från fliken %s hit','Svenska fackord och bibehållen platshållare.'),
15:('Appnyckel','Svensk sammansättning för fältetikett.'),
16:('Apphemlighet','Svensk sammansättning för fältetikett.'),
17:('Klistra in koden som Dropbox visar','Kort instruktion.'),
18:('Dropbox-kod','Etablerad svensk sammansättning.'),
19:('Formuläret har löpt ut. Börja om.','Delar två fristående instruktioner med punkt.'),
20:('Klistra in koden som Dropbox visar när du har godkänt Ampache','Klargör när koden visas.'),
21:('Anslut Dropbox-katalogen ”%s”','Använder svenska citattecken och bevarar katalognamnets platshållare.'),
22:('Anslut','Kort knapptext.'),
23:('Klicka på %s, logga in om du blir ombedd och klicka sedan på %s','Bevarar båda platshållarna och instruktionernas ordning.'),
24:('Ge Ampache åtkomst i Dropbox','Naturlig behörighetsåtgärd.'),
25:('Tillåt','Kort knapptext.'),
26:('Dropbox-katalogen är inte ansluten. Klicka på ”Anslut till Dropbox” på dess rad.','Två tydliga instruktioner; svenska citattecken.'),
27:('Dropbox accepterar inte längre den här katalogen (%s). Klicka på ”Anslut till Dropbox” på dess rad för att ge Ampache åtkomst igen.','Bevarar platshållaren och beskriver återanslutningen.'),
}
review=[]; changes=[]
for j,(u) in enumerate(new[:28]):
 if j not in translations: raise ValueError(f'missing translation {j}')
 src=(u.get('source') or {}).get('other',''); before=(u.get('translation') or {}).get('other','')
 if before: raise RuntimeError(f'expected empty target {j}, got {before!r}')
 target,reason=translations[j]
 # Placeholders must match exactly as a multiset.
 import re
 token=lambda s:sorted(re.findall(r'%(?:\d+\\$)?[sd]|%%',s))
 if token(src)!=token(target): raise ValueError(f'placeholder mismatch {j}: {src!r} -> {target!r} {token(src)} {token(target)}')
 rec={'id':u['id'],'resource':u['resource'],'order':u['appearance_order'],'new_index':j,'source':src,'context':u.get('context') or '', 'target_before':before,'target_after':target,'decision':'translate','reason':reason}
 # Guard against concurrent edits before update.
 current=requests.get(base+'/'+u['id'],headers=H,timeout=60);current.raise_for_status();attrs=current.json()['data']['attributes']
 if (attrs.get('strings') or {}).get('other','')!=before:raise RuntimeError(f'Live target changed at {u["appearance_order"]}')
 payload={'data':{'type':'resource_translations','id':u['id'],'attributes':{'strings':{'other':target}}}}
 r=requests.patch(base+'/'+u['id'],headers=H,json=payload,timeout=60);r.raise_for_status()
 rb=requests.get(base+'/'+u['id'],headers=H,timeout=60);rb.raise_for_status();a=rb.json()['data']['attributes'];got=(a.get('strings') or {}).get('other','')
 if got!=target:raise RuntimeError(f'readback mismatch at {u["appearance_order"]}: {got!r}')
 rec['api_readback']=True;rec['reviewed_flag_after']=a.get('reviewed',False)
 u['translation']={'other':got};u['reviewed']=a.get('reviewed',False);u['proofread']=a.get('proofread',False);u['finalized']=a.get('finalized',False)
 review.append(rec);changes.append(rec.copy())
(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'review-new-000-027.json').write_text(json.dumps({'project':'Ampache','resource':'messagespot','language':'sv_SE','batch':'104 previously untranslated rows; first 28 reviewed','rows_reviewed':len(review),'rows_api_readback_verified':len(review),'changes':len(changes),'reviewer_flags_set':False,'rows':review},ensure_ascii=False,indent=2)+'\n')
(D/'changes-new-000-027.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(review),'API writes',len(changes),'readback verified',sum(x['api_readback'] for x in review),'reviewer flags set',0)
