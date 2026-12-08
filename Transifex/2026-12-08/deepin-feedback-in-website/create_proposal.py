import json,re
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'before.json').read_text())
body={
3:'Skicka synpunkter',4:'Åtgärdade problem',5:'Lista med synpunkter',6:'Mina synpunkter',7:'Hantera',
10:'Så skickar du in en synpunkt:',11:'Skicka',12:'Bifoga en logg när du skickar in ärendet. Då blir det lättare för oss att felsöka och hitta problemet.',
13:'<p class="tips-top">För att vi ska kunna hjälpa dig att lösa problemet rekommenderar vi att du öppnar Deepin User Feedback från programstartaren. Då hämtar systemet automatiskt loggen för det aktuella felet.</p>',
15:'Skickades',16:'Tack för din synpunkt. Vi behandlar den så snart som möjligt och försöker åtgärda problemet.',17:'Visa ärendet',18:'Skicka en till',
20:'<a class="submit_again f-ftright">Försök igen</a>',21:'Felaktigt e-postformat',22:'Felaktigt datumformat',23:'Samlar in systemlogg',
25:'Ange en tydlig rubrik för ditt förslag eller problem',26:'Ange en tydlig beskrivning av ditt förslag eller problem',27:'Ladda upp en skärmbild eller fil som hör till problemet. Du kan också dra och släppa filer.',28:'Högst fyra bifogade filer, max 15 MB per fil.',29:'E-post',30:'Dra och släpp filen här',31:'1. Beskrivning av problemet eller förslaget',
33:'2. Så återskapar du problemet',35:'3. Versionsinformation',36:'Systemversion:',37:'Programversion:',38:'Kärnversion:',
42:'När problemet uppstår följer du anvisningarna nedan direkt. Då kan vi lättare hitta och lösa problemet:',
43:'Klicka på `Deepin User Feedback` i programstartaren så hämtas loggfilen automatiskt;',44:'Kör kommandot `deepin-feedback` i terminalen för att hämta loggfilen automatiskt;',45:'Kör kommandot `sudo deepin-feedback-cli` i terminalen för att paketera systemloggen automatiskt;',
46:'Om vi inte behöver loggfiler kan du skicka en skärmbild, video eller GIF (du kan till exempel spela in med Deepin Screen Recorder) som underlag;',47:'Om du bara vill lämna ett förslag eller en beskrivning behöver du inte bifoga bilder eller loggar.',48:'Regler för att skicka in synpunkter',49:'3. Hur ofta problemet uppstår',
50:'Ladda upp systemlogg',51:'Laddar upp systemlogg',52:'Filen har laddats upp. Försök att ',53:'försöka igen',54:'Privata uppgifter samlas inte in',
56:'Vi förbättrar kontinuerligt varje liten detalj i användarupplevelsen',57:'Efter 21 systemuppdateringar och 328 programvaruuppdateringar har 367 funktioner förbättrats och fel åtgärdats.',
59:'Lista med synpunkter',60:'Alla kategorier',61:'Okategoriserade',63:'Väntar på granskning',64:'Pågår',65:'Åtgärdat',66:'Stängt',67:'Alla statusar',68:'Rekommenderade',69:'Rekommendera',70:'Ta bort rekommendationen',71:'Alla synpunkter',72:'Rekommenderade synpunkter',74:'Statuslista',75:'Synpunkt inskickad av :name',76:'Ärendet är :status',77:'Du får uppdateringar om ärendet om du börjar bevaka det.',78:'Jag vill rapportera ett annat problem',79:'Klicka för att kommentera',80:'Avbryt',81:'Svara',82:'Öppna i Bugzilla',83:'Stäng ärendet',84:'Öppna igen',85:'Det gick inte att öppna Bugzilla',86:'Öppnade i Bugzilla kl. :time',87:'Bevaka',88:'stängt',89:'Sluta bevaka',90:'Relaterade synpunkter',91:'Skicka',92:'Okänd användare',93:'Okategoriserad',94:'Bevakar',96:'Inskickade synpunkter',97:'Bevakade synpunkter',98:'Sluta bevaka',
101:'Medlemshantering',102:'Uppdatering av logg',103:'Superadministratör',104:'Administratör',105:'Inaktivera',106:'Inaktiverad',107:'Aktivera',108:'Lägg till administratör',109:'Ange ditt Deepin-ID eller din e-postadress',110:'Lägg till som administratör',111:'Observera: En tillagd administratör kan inaktiveras, men inte tas bort. Lägg till med försiktighet',112:' Kunde inte hittas',113:'Sök',114:'Fel',
116:'Redigera',117:'Ta bort',118:'Ny',119:'Ange datum (MM/DD/YYYY)',120:'Ange kinesisk rubrik',121:'Ange kinesiskt innehåll',122:'Ange engelsk rubrik',123:'Ange engelskt innehåll',124:'Skicka logg',125:'Loggen har skickats',126:'Visa logg',127:'Fortsätt skicka',
130:'Sök',131:'Tyvärr hittades inga matchande resultat.',133:'Det gick inte att hitta loggen',134:'Datum',135:'Kinesisk rubrik',136:'Kinesiskt innehåll',137:'Engelsk rubrik',138:'Engelskt innehåll',139:'Får inte vara tomt',140:'Det gick inte att skicka. Försök igen.',141:'Det gick inte att hitta synpunkten',142:'Det gick inte att spara',143:'Det gick inte att spara',144:'Fel',145:'Kategorin finns inte',146:'Du saknar behörighet att visa ärendet',147:'Du är inte inloggad och kan därför inte skicka synpunkten',148:'Rubrik',149:'Innehåll',150:'E-post',151:'Det gick inte att hitta synpunkten',152:'Användaren är inte inloggad',153:'Den inloggade användaren är inte administratör',154:'Felaktig parameter',155:'Ärendet har redan skickats till Bugzilla. Skicka inte in det igen.',156:'Kategorin finns inte',157:'Det gick inte att börja bevaka',158:'Det gick inte att sluta bevaka',159:'Det gick inte att hitta användaren',160:'Administratören finns redan',161:'Du saknar behörighet',
163:'Nätverksfel. Kontrollera anslutningen',164:'Inga sökförslag',165:'Åtgärden misslyckades. Försök igen senare',166:'Filformatet stöds inte. Ladda upp ett komprimerat arkiv!',167:'Filen laddas upp. Vänta eller ta bort uppladdningen',168:'Inga kommentarer',169:'Officiell',170:'Du har inte fyllt i någon information',171:'Logga in',172:'Logga ut',173:'Titeln är för lång',174:'Föregående',175:'Nästa',176:'Registrera'
}
# These are syntactic PHP array/closure rows or HTML comments, not user-visible text.
nontranslate={1:'PHP locale-array declaration',2:'PHP array key/declaration',8:'PHP array closure',9:'PHP array key/declaration',14:'PHP array key/declaration',19:'PHP array key/declaration',24:'PHP array key/declaration',32:'HTML comment/instruction, not displayed',34:'HTML comment/instruction, not displayed',39:'HTML comment/example, not displayed',40:'HTML comment/example, not displayed',41:'HTML comment/example, not displayed',55:'PHP array key/declaration',58:'PHP array key/declaration',62:'PHP array key/declaration',73:'PHP array key/declaration',95:'PHP array key/declaration',99:'PHP array key/declaration',100:'PHP array key/declaration',115:'PHP array key/declaration',128:'PHP array closure',129:'PHP array key/declaration',132:'PHP array key/declaration',162:'PHP array key/declaration',177:'Official service identifier; retain Deepin ID'}
assert set(body).isdisjoint(nontranslate)
assert set(body)|set(nontranslate)==set(range(1,len(rows)+1)), (len(rows), sorted(set(range(1,len(rows)+1))-(set(body)|set(nontranslate))))
for i,r in enumerate(rows,1):
 src=r['source']
 if i in body:
  m=re.match(r'^(.*=>\s*)([\'"])(.*)([\'"])(,?)$',src,re.S)
  if not m or m.group(2)!=m.group(4): raise ValueError(f'not a PHP value at {i}: {src!r}')
  # Build a PHP source line with the original keys, string delimiters and trailing comma.
  r['proposed']=m.group(1)+m.group(2)+body[i]+m.group(4)+m.group(5)
  r['review_disposition']='translated-locally-unpublished'
 else:
  r['proposed']=src
  r['review_disposition']='not-translatable-source-artifact' if i not in (177,) else 'retained-official-identifier'
  r['review_note']=nontranslate[i]
 r['review_order']=i
(D/'review-proposal.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'proposal.txt').write_text('\n'.join(f"{i:03d} [{r['review_disposition']}] {r['source']} => {r['proposed']}" for i,r in enumerate(rows,1))+'\n')
for i,r in enumerate(rows,1): print(f"{i:03d} [{r['review_disposition']}] {r['source']} => {r['proposed']}")
