import json, polib
from pathlib import Path
p=Path('GNOME-granskning/evolution/gnome-51/po')
po_path=p/'evolution.gnome-51.sv.reviewed.po'
po=polib.pofile(str(po_path))
fix={
320:'Aktivera automatiska PGP- eller S/MIME-signaturer när du svarar på ett meddelande som också är signerat med PGP eller S/MIME.',
321:'Koda filnamn på Outlook-/Gmail-vis',
322:'Koda filnamn i e-postrubriker på samma sätt som Outlook och Gmail gör, så att de visar filnamn med UTF-8-tecken som skickats från Evolution korrekt. De följer inte RFC 2231 utan använder den felaktiga standarden RFC 2047.',
323:'Skicka meddelanden via utkorgen',
324:'Spara alltid meddelanden i utkorgen när de skickas, så att användaren kan välja när de ska skickas.',
325:'Fördröjning innan utkorgen töms vid sändning via utkorgen',
326:'Fördröjning i minuter innan utkorgen töms. Värden under 0 innebär att den aldrig töms, 0 att den töms direkt och övriga värden anger fördröjningen i minuter.',
329:'Placera personliga signaturer överst i svar',
330:'Användare kan bli mycket upprörda över var signaturen ska placeras i ett svar. Detta avgör om signaturen placeras överst eller nederst i meddelandet.',
332:'Ange TRUE (sant) om signaturavgränsaren inte ska läggas till före signaturen när ett meddelande skrivs.',
334:'Om värdet är TRUE behålls den ursprungliga meddelandesignaturen i svar. Annars tas signaturen och allt efter den bort när meddelandet besvaras.',
335:'Ignorera sändlistans Reply-To:-rubrik',
336:'Vissa sändlistor anger en Reply-To:-rubrik för att lura användare att skicka svar till listan, även när de ber Evolution att svara privat. Om det här alternativet är TRUE försöker Evolution ignorera sådana Reply-To:-rubriker och följa ditt val. Med åtgärden för privat svar skickas svaret privat; med åtgärden ”Svara till lista” skickas det till listan. Detta görs genom att jämföra Reply-To:-rubriken med List-Post:-rubriken, om en sådan finns.',
337:'Lista över lokaliserade ”Re”-förkortningar',
338:'Kommaseparerad lista över lokaliserade varianter av ”Re” som ska hoppas över i ämnesraden när ett meddelande besvaras, utöver standardprefixet ”Re”. Exempel: ”SV,AV”.',
339:'Lista över lokaliserade avskiljare för ”Re”',
340:'Lista över lokaliserade avskiljare för ”Re” som ska hoppas över i ämnesraden när ett meddelande besvaras, utöver standardavskiljarna ”:” och Unicode-tecknet ”︰”.',
341:'Använd lokaliserade ”Fwd”/”Re” i meddelandets ämne',
342:'Om värdet är true används den aktuella språkversionens lokaliserade ”Fwd”/”Re” i ämnesraden vid svar och vidarebefordran. Annars används den olokaliserade versionen.',
344:'Radbryt automatiskt efter det angivna antalet tecken.',
345:'Antal Till- och Kopia-mottagare som ska utlösa frågan ”prompt-on-many-to-cc-recips”',
346:'Visa en fråga när antalet Till- och Kopia-mottagare når det här värdet.',
347:'Visa alltid huvudverktygsfältet',
348:'Om värdet är ”true” visas huvudverktygsfältet.',
349:'Visa alltid redigeringsverktygsfältet',
350:'Om värdet är ”true” visas redigeringsverktygsfältet.',
351:'Visa alltid knapparna Signera och Kryptera i verktygsfältet',
352:'Om värdet är ”true” visas knapparna Signera och Kryptera för PGP eller S/MIME alltid i meddelanderedigerarens verktygsfält. Annars visas de bara när de används.',
354:'Om värdet är ”true” radbryts citerad text i svar.',
355:'Klistra in oformaterad text som förformaterad',
356:'Om detta är aktiverat klistras oformaterad text in i meddelanderedigeraren som ett förformaterat stycke. Annars klistras den in som ett normalt stycke.',
357:'Konvertera UTC-tid i svarsinledningen till lokal tid',
358:'Ska tidsangivelsen i svarsinledningen konverteras till lokal tid när den är i UTC i meddelandet?',
359:'Konvertera tid i svarsinledningen till lokal tid',
360:'Ska tidsangivelsen i svarsinledningen konverteras till lokal tid? Detta gäller alla tider, inte bara UTC-tider, som inställningen ”composer-reply-credits-utc-to-localtime” kan användas för.',
361:'Använd användarens datumformat i svarsinledningen',
362:'Ska datumet i svarsinledningen visas i användarens datumformat? Om detta inte är aktiverat visas rubrikvärdet från det ursprungliga meddelandet.',
364:'Ska ett meddelande även markeras som läst när det besvaras och markeras som besvarat?',
365:'Ska redigeraren för oformaterad text starta i förformaterat styckeläge?',
366:'När detta är aktiverat används förformaterat styckeläge för nya meddelanden med oformaterad text. Annars används normalt styckeläge.',
367:'Ska ledtråden Content-Disposition:inline i meddelanderubriken följas?',
368:'Ange ”false” för att blockera automatisk visning av bilagor med Content-Disposition: inline.',
369:'Filformat att spara i vid dra-och-släpp',
370:'Kan vara ”mbox”, ”eml” eller ”pdf”. Om flera meddelanden är markerade växlas ”eml” till ”mbox”.',
373:'Aktivera eller inaktivera sökning medan du skriver',
374:'Aktivera sökning i sidopanelen för att söka interaktivt bland mappnamn.',
375:'Aktivera eller inaktivera rullning med blankstegstangenten',
376:'Aktivera detta om du vill använda blankstegstangenten för att rulla i meddelandeförhandsvisningen, meddelandelistan och mapplistan.',
377:'Använd liknande visningsinställningar för meddelandelistor i alla mappar',
378:'Använd liknande visningsinställningar för meddelandelistor i alla mappar.',
379:'Använd samma sökinställningar i alla mappar',
380:'Gäller endast tillsammans med inställningen ”global-view-setting”.',
381:'Markera citat i meddelandeförhandsvisningen',
382:'Markera citat i meddelandeförhandsvisningen.',
383:'Färg för citatmarkering',
384:'Färg för citatmarkering.',
385:'Aktivera/inaktivera textmarkörläge',
386:'Aktivera textmarkörläge så att en textmarkör visas när du läser e-post.',
387:'Standardteckenkodning för visning av meddelanden',
388:'Standardteckenkodning för visning av meddelanden.',
391:'Om förhandsvisningen visar ett meddelande som försöker hämta fjärrinnehåll, men användaren eller webbplatsen inte tillåter hämtningen, visas en avisering överst i förhandsvisningspanelen.',
392:'Visa animeringar',
395:'Visa alla rubriker när ett meddelande visas.',
397:'Varje rubrik representeras av ett par: rubriknamnet och ett booleskt värde som anger om rubriken är aktiverad. Inaktiverade rubriker visas inte när ett meddelande visas, men finns ändå med i Inställningar.',
398:'Visa avsändarens foto',
399:'Visa avsändarens foto i meddelandets läsruta.',
}
for i,t in fix.items(): po[i].msgstr=t
po.save(str(po_path))
mp=p/'row-review-progress.json'; m=json.loads(mp.read_text()); rs=m['reviewed_keys']; seen={r['po_index'] for r in rs}
for i in range(320,400):
 if i in seen: raise SystemExit(f'already reviewed {i}')
 result='corrected' if i in fix else 'reviewed-no-change'
 rs.append({'msgid':po[i].msgid,'msgctxt':po[i].msgctxt or None,'po_index':i,'result':result,'reviewed_date':'2026-12-05','batch':'batch-5'})
rs.sort(key=lambda r:r['po_index']); m['reviewed_keys']=rs; m['reviewed_count']=len(rs); m['remaining_count']=6388-len(rs)
m.setdefault('batches',[]).append({'batch':'batch-5','range':'POT entries 320–399','rows_reviewed':80,'corrected':len(fix),'new_translations':0})
mp.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print('batch rows',80,'corrections',len(fix),'reviewed total',len(rs),'remaining',6388-len(rs))
