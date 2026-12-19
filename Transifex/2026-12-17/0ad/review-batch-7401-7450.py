import json,time
from pathlib import Path
import requests
from polib import POFile,POEntry
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());pre=json.loads((root/'preflight-7401-7450.json').read_text());start,end=7401,7450
replacement={
7406:'Börja med att markera byggnaden Samhällscentrum genom att klicka på den. Då visas en markeringsring i din spelarfärg.',
7410:'Den översta raden med knappar visar porträtt av enheter som kan tränas i byggnaden. På den eller de nedersta raderna visas teknologier som går att forska om. För markören över ikonen II. Då visas ett verktygstips som förklarar att du behöver bygga fler byggnader och samla in mer mat och virke för att gå vidare till stadsfasen.',
7412:'Du börjar med två huvudtyper av enheter: civila och medborgarsoldater. Civila är ekonomiska enheter med få hälsopoäng och liten eller ingen attackstyrka. Medborgarsoldater arbetar vanligtvis, men kan ta till vapen när det behövs. Det finns två typer av medborgarsoldater: infanteri och kavalleri. Civila och medborgarsoldater till fots kan samla in alla landbaserade resurser, medan beridna medborgarsoldater bara kan samla in kött från djur.',
7413:'Som tumregel gäller att vänsterklick markerar enheter och att högerklick med en markerad enhet ger en order (samla in, bygga, strida och så vidare).',
7418:'3) Dubbelklicka på en enhet för att markera alla enheter av samma typ i den synliga delen av kartan. Håll ned %(hotkey2)s och dubbelklicka för att markera alla enheter av samma typ på hela kartan.',
7420:'I det här läget är mat och virke de viktigaste resurserna för att utveckla ekonomin.',
7421:'Låt oss börja med att samla mat. Civila samlar in grönsaker snabbare än andra enheter. Markera dem och beordra dem att samla in bären sydost om samhällscentrumet genom att högerklicka på dem.',
7422:'Låt oss nu samla virke med dina medborgarsoldater till fots. Markera dem och beordra dem att samla virke genom att högerklicka på närmaste träd.',
7423:'Beridna medborgarsoldater är bra på att jaga. Välj din beridna medborgarsoldat och beordra den att slakta kycklingarna runt samhällscentrumet på samma sätt.',
7426:'Låt oss först ställa in en samlingspunkt. Om du ställer in en samlingspunkt vid en byggnad som kan träna enheter får nya enheter automatiskt en uppgift när träningen är klar. Vi vill att de nytränade enheterna ska samla virke vid träden söder om samhällscentrumet. Markera samhällscentrumet genom att klicka på det och högerklicka sedan på ett av träden.',
7427:'Markera samhällscentrumet. För markören över ett träd och högerklicka när pekaren ändras till en virkesikon.',
7428:'Samlingspunkter visas med en liten flagga i änden av den blå linjen.',
7429:'När samlingspunkten är inställd kan vi träna fler enheter, som då automatiskt utför sin tilldelade uppgift.',
7430:'Medborgarsoldater samlar in virke snabbare än civila. Markera samhällscentrumet och håll ned %(hotkey)s medan du klickar på den andra enhetsikonen, hopliterna. Håll ned %(hotkey)s för att träna en grupp om fem enheter. Du kan också träna en enhet i taget genom att klicka, men det går snabbare att träna fem enheter samtidigt än en i taget.',
7432:'Den andra ikonen föreställer hopliterna.',
7433:'Resurser',
7434:'Titta på panelen högst upp på skärmen. Uppe till vänster visas hur mycket du har av varje resurs (mat, virke, sten och metall). När arbetarna lämnar in resurser vid samhällscentrumet eller en annan avlämningsplats ökar mängden av motsvarande resurs.',
7435:'Kom ihåg att insamlade resurser måste lämnas vid en avlämningsplats för att räknas. Försök alltid minimera avståndet mellan resurserna och närmaste avlämningsplats, så går insamlingen snabbare.',
7438:'Förråd',
7440:'Eftersom arbetarna måste lämna virket vid samhällscentrumet påverkas insamlingstakten negativt av avståndet. Bygg därför ett förråd nära träden. Förrådet fungerar som avlämningsplats för virke, sten och metall.',
7441:'Markera dina fem nytränade medborgarsoldater och öppna byggpanelen längst ned till höger. Klicka på förrådsikonen, flytta muspekaren så nära träden som möjligt och klicka på en giltig plats för att bygga avlämningsplatsen. På ogiltiga (blockerade) platser visas byggnadens förhandsvisning i rött.',
7445:'Vi verkar ha tillräckligt många arbetare som samlar virke. Ta bort samhällscentrumets nuvarande samlingspunkt genom att markera det och högerklicka på samhällscentrumet. Då stryks flaggan som visar samlingspunkten över.',
7446:'Låt oss träna några medborgare för att samla in mer mat. Markera samhällscentrumet, håll ned %(hotkey)s och klicka på medborgarikonen för att träna fem medborgare.',
7448:'Den första ikonen föreställer de civila enheterna.',
7449:'Enheterna blir snart klara.\nUnder tiden tittar du på befolkningstalet i panelen högst upp. Det är det femte värdet från vänster, efter resurserna. Det är klokt att hålla ett öga på det: befolkningstalet visar den aktuella befolkningen (även enheter som tränas) och befolkningsgränsen, som bestäms av byggnaderna du har uppfört.',
7450:'Vänta tills träningen av medborgarna är klar.'}
notes={7410:'Rättar två betydelsefel: enheter tränas, inte byggs, och teknologier kan forskas om. Gör kraven för stadsfasen tydliga.',7412:'Förtydligar enhetstyper och rättar att kavalleriet består av beridna medborgarsoldater.',7413:'Högerklick ger en order; de uppräknade exemplen formuleras som verb.',7418:'Visible window avser den synliga delen av kartan, inte ett fönster i gränssnittet.',7423:'Rättar pronomenfelet: ett kavalleri fick tidigare ett maskulint pronomen. Formulerar ordern utan pronomen.',7426:'Förklarar att nytränade enheter automatiskt får en uppgift via byggnadens samlingspunkt.',7428:'Linjens ände uttrycks idiomatiskt som i änden av linjen.',7429:'Units are trained in this context; skapa fler enheter ersätts med träna fler enheter.',7430:'Rättar enhetsnamnet Hoplites och skriver fem med bokstäver; behåller snabbtangentens funktion.',7433:'Panelen visar resursmängder, inte ett resursförråd som byggnad eller lager.',7435:'Ersätter det kalkerade insamlingseffektivitet med den konkreta effekten: kortare transportsträcka ger snabbare insamling.',7438:'Storehouse är projektets etablerade term förråd, inte lagerhus.',7440:'Rättar den felvända orsakssatsen så att det är det långa avståndet som försämrar insamlingstakten.',7441:'Medborgarsoldater tränas; förbättrar bygginstruktionens ordval och flyttar byggnadsförhandsvisningen till en naturlig sats.',7445:'Förklarar att samlingspunkten tas bort och att flaggan då stryks över.',7446:'Standardiserar train som träna och använder sammansättningen medborgarikonen.',7448:'Civilians avser civila enheter; föreställer är naturligare om en ikon.',7449:'Rättar befolkningsräkning och beskriver panelvärdet och gränsen naturligt.'}
review=[]
for j,i in enumerate(range(start,end+1)):
 r=rows[i-1];before=dict(pre[j]['live']);after=dict(before)
 if i in replacement:after['other']=replacement[i]
 review.append({'row':i,'translation_id':r['translation_id'],'source':r['source'],'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','rationale':notes.get(i,'Källtext och svensk måltext granskades rad för rad; korrekt befintlig formulering behålls.')})
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in review:
 q=s.get(base+x['translation_id'],timeout=60);q.raise_for_status();a=q.json()['data']['attributes']
 if (a.get('strings') or {})!=x['target_before']:raise RuntimeError('Live changed before patch at row '+str(x['row']))
 time.sleep(.06)
for x in review:
 if x['target_after']!=x['target_before']:
  q=s.patch(base+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['target_after'],'reviewed':True}}},timeout=60);q.raise_for_status();time.sleep(.12)
read=[]
for x in review:
 q=s.get(base+x['translation_id'],timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['target_after'] or a.get('reviewed') is not True:raise RuntimeError('Readback mismatch row '+str(x['row']))
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'live_forms':got,'target_matches_review':True,'reviewed':True});time.sleep(.06)
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-7401-7450.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO, previous translation backup, and the 0 A.D. terminology decisions; tutorial mechanics checked against game UI and source instructions.','changes_proposed':sum(x['target_after']!=x['target_before'] for x in review),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile();po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-19 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1];po.append(POEntry(msgctxt=x['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-7401-7450.sv.po'));(root/'batch-7401-7450-targets.txt').write_text('\n'.join(e.msgstr for e in po)+'\n');(root/'batch-7401-7450-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_review':50,'reviewed_true':50,'patched_rows':[x['row'] for x in review if x['target_after']!=x['target_before']],'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text());p['rows_reviewed_line_by_line']=end;p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']:p['completed_ranges'].append([start,end])
n=sum(x['target_after']!=x['target_before'] for x in review);p['unique_corrections_submitted_and_readback_verified']+=n;p['api_patch_requests_including_punctuation_restore']+=n;p['reviewed_status_verified_for_changed_translations']+=n;(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'reviewed':50,'patched':[x['row'] for x in review if x['target_after']!=x['target_before']],'corrections':n},ensure_ascii=False))
