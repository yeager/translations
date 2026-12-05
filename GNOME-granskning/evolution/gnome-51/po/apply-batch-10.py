import json, polib
from pathlib import Path
p=Path('GNOME-granskning/evolution/gnome-51/po')
po_path=p/'evolution.gnome-51.sv.reviewed.po';po=polib.pofile(str(po_path))
fix={
720:'Anger om menyraden ska visas.',
721:'Verktygsfältet visas',
722:'Anger om verktygsfältet ska visas.',
723:'Sidopanelen visas',
724:'Anger om sidopanelen ska visas.',
725:'Statusraden visas',
726:'Anger om statusraden ska visas.',
727:'ID:t eller aliaset för komponenten som ska visas som standard vid start.',
728:'Standardbredd för sidopanelen',
729:'Sidopanelens standardbredd, i bildpunkter.',
730:'Aktivera WebKits särskilda utvecklarfunktioner',
731:'Evolution måste startas om när det här alternativet ändras.',
732:'Den senast använda filändelsen vid säkerhetskopiering av Evolution-data.',
733:'Filändelsen kan vara ”.gz” eller ”.xz” och avgör vilken ändelse som förväljs i filväljaren.',
734:'URI-prefix för webbsökningar med markerad text',
735:'Prefixet till en URL för webbsökningar. Den markerade texten kodas för användning i webbadressen och läggs till prefixet. URI:n ska börja med https://.',
736:'Minsta teckenstorlek som används av WebKitGTK',
737:'Den minsta teckenstorleken, i bildpunkter, för text som visas i WebKitGTK. Inställningen anger den absoluta nedre gränsen. Värden som inte är 0 kan förstöra sidornas layout. Negativa värden behandlas som 0.',
738:'Ytterligare tecken som inte får förekomma i filnamn',
739:'När filnamn skapas från anpassade strängar ersätts icke-utskrivbara eller reserverade tecken med understreck. Här anges ytterligare tecken som också ska ersättas, till exempel `_`.',
740:'Åsidosätt ikonstorleken i verktygsfältet',
741:'Styr ikonstorleken i verktygsfältet. Värdet ”default” låter systemet eller programkoden välja den lämpligaste storleken. Programmet måste startas om när alternativet ändras.',
742:'Anger om programmet ska använda en rubrikrad.',
743:'När alternativet är aktiverat läggs knappar till i rubrikraden. Det gäller även dialogrutor. Programmet måste startas om när alternativet ändras.',
744:'Anger om enbart ikonknappar ska användas i rubrikraden.',
745:'När alternativet är aktiverat används enbart ikonknappar i rubrikraden. Annars kan vissa knappar även visa text när det finns tillräckligt med utrymme.',
746:'Anger om Markdown-redigeraren ska visa en förhandsgranskning i realtid.',
747:'När detta är aktiverat visas en förhandsgranskning bredvid texten i Markdown-redigeraren. Den uppdateras medan du skriver.',
748:'Anger om symboliska ikoner ska prioriteras.',
749:'Styr om programmet ska prioritera symboliska ikoner. Värdet ”auto” känner av om ikontemat använder symboliska ikoner. Symboliska ikoner kan inte användas om ikontemat saknar dem. På samma sätt kan färgikoner inte användas om de saknas.',
750:'Anpassat kommando för att konvertera Markdown till HTML',
751:'Om värdet inte är tomt används det som ett kommando för att konvertera Markdown till HTML. Det kan även innehålla ytterligare argument, men inte skalvariabler eller liknande. Kommandot ska läsa Markdown från standardinmatningen och skriva HTML-data till standardutmatningen. Det kan anropas mycket ofta, även medan användaren skriver, så det måste vara snabbt för att inte blockera programmet.',
752:'Ytterligare argument till markdown-to-html-command för att få med källpositioner i HTML-utdata',
753:'Markdown-redigeraren kan även begära källpositioner i form av extra attribut av typen `data-sourcepos`. Då läggs det här argumentet till kommandoraden för `markdown-to-html-command`. Lämna det tomt om kommandot inte stöder det.',
754:'Använd endast lokala skräpposttester.',
755:'Använd endast lokala skräpposttester (ingen DNS).',
756:'Fullständig sökväg till SpamAssassin-kommandot',
757:'Fullständig sökväg till ett SpamAssassin-kommando. Om ingen sökväg anges används den som fastställdes vid kompileringen, vanligtvis /usr/bin/spamassassin. Kommandot får inte innehålla andra argument.',
758:'Fullständig sökväg till kommandot sa-learn',
759:'Fullständig sökväg till ett sa-learn-kommando. Om ingen sökväg anges används den som fastställdes vid kompileringen, vanligtvis /usr/bin/sa-learn. Kommandot får inte innehålla andra argument.',
760:'Anger om modulen text-highlight är aktiverad.',
761:'Temat som ska användas. Standardvärdet är ”bclear”.',
762:'Använd ”highlight --list-scripts=themes” för att visa installerade teman och välj sedan ett av dem. Ändringen börjar gälla när meddelandedelen formateras om, till exempel via högerklick → Formatera som → …',
764:'Grupprogramsvit',
765:'Evolution – e-post och kalender',
766:'Hantera e-post, kontakter och kalender.',
767:'e-post;kalender;kontakt;adressbok;uppgift;',
775:'Evolution är ett program för hantering av personlig information med integrerat stöd för e-post, kalender och adressbok.',
776:'Evolution stöder många branschstandardiserade dataformat och nätverksprotokoll för informationsutbyte, med särskilt fokus på att följa standarder och värna säkerheten. Programmet kan även integreras smidigt med Microsoft Exchange via tillägget ”Exchange Web Services” (EWS).',
779:'kalenderhantering',
781:'möten',
782:'bokningar',
795:'E-post – klassisk vy',
796:'E-post – vertikal vy',
}
for i,t in fix.items():po[i].msgstr=t
po.save(str(po_path))
mp=p/'row-review-progress.json';m=json.loads(mp.read_text());rs=m['reviewed_keys'];seen={x['po_index'] for x in rs}
for i in range(720,800):
 if i in seen: raise SystemExit(f'already reviewed {i}')
 rs.append({'msgid':po[i].msgid,'msgctxt':po[i].msgctxt or None,'po_index':i,'result':'corrected' if i in fix else 'reviewed-no-change','reviewed_date':'2026-12-05','batch':'batch-10'})
rs.sort(key=lambda x:x['po_index']);m['reviewed_keys']=rs;m['reviewed_count']=len(rs);m['remaining_count']=6388-len(rs);m.setdefault('batches',[]).append({'batch':'batch-10','range':'POT entries 720–799','rows_reviewed':80,'corrected':len(fix),'new_translations':0});mp.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print('batch rows 80 corrections',len(fix),'reviewed total',len(rs),'remaining',m['remaining_count'])
