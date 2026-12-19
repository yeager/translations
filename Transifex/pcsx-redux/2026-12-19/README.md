# PCSX-Redux — svensk radgranskning

Granskad 2026-12-19 mot aktuell Transifex-API för `i18n/pcsx-redux.pot (main)`.

- Aktuell katalog: **1 277** rader; alla 1 277 har svensk måltext och ingen är tom. Den äldre inventeringens 194 tomma rader är inaktuell.
- Den äldre PO-snapshoten innehöll 1 081 poster. I det här arbetet radgranskades 207 aktuella källsträngar som saknades i snapshoten, 450 befintliga rader där aktuell svenska skilde sig från PO-versionen och 3 extra felsökningsmeddelanden. Totalt: **662** aktuella rader granskades eller jämfördes denna arbetsomgång; korrigeringsposten för dithering räknas i täckningsmängden men inte som en extra ny radgranskning. En separat kontroll rättade även den tidigare granskade termen `Dithering` som felaktigt stod kvar på engelska i API:t.
- Tidigare backup dokumenterar 168 aktuella radgranskningar. Den äldre radgranskade PO-filen matchar dessutom 600 aktuella käll-/målpar exakt; efter avdrag för 147 överlapp med nya granskningsposter är **1 277 av 1 277** aktuella rader dokumenterade; **inga återstår**. Projektet är inte färdiggranskat.
- 119 ändringar skickades till Transifex och lästes tillbaka via API. De korrigerar teknisk betydelse, felsökningsloggarnas dåtid, kartläggningsbeteende, GPU-dumpterminologi, kontrollernamn, MIPS-överflöden och svensk terminologi för ljuspistoler.
- Källkoden visar att brytpunkterna utlöses vid åtkomst som inte tidigare kartlagts; strängarna beskriver därför åtkomst **utanför kartan**. GPU-dumparnas filåtgärder använder nu samma svenska term som menyn.
- Transifex visar en officiellt granskad rad. Granskningsflaggan sattes inte via API; endast översättningsändringar som kontots behörighet tillåter uppdaterades.

## Kvalitetskontroller

`msgfmt --check` passerade för granskade PO-filer. `l10n-lint --terminology` rapporterade inga fel eller varningar. `svlang svengelska` hittade inga anglicismer. Skrivregelkontrollen godkände 150-radersomgångarna; 207-radersomgången bevarar avsiktliga kolumnmellanslag i GPU-statistik. Hunspell-träffar granskades som produktnamn, formatkoder, identifierare eller facktermer. Swedish FOSS Terminology, aktuell källkod och PCSX-Redux-TMX användes som stöd.

I grafikdialogen betyder dithering ett finkornigt mönster av bildpunkter; därför används **gitter** i denna kontext.

## TMX

Den kanoniska filen är `projekt/sv-pcsx-redux.tmx`. De granskade käll-/målparen fanns redan där som poster utan ID eller med etablerade ID. De återanvändes i stället för att dupliceras; ID tilldelades där de saknades och 23 målsegment uppdaterades. XML parsades och unika ID verifierades.

## Underlag

`live-rows-reviewed.json` innehåller aktuell API-återläsning av hela resursen. Granskningsraderna finns i `line-review-new-207.json`, `line-review-catalog-50.json`, `review-batch-051-100.json`, `review-batch-101-150.json`, `review-batch-151-200.json`, `review-batch-201-250.json`, `review-batch-251-300.json`, `review-batch-301-350.json`, `review-batch-351-400.json`, `review-batch-401-450.json`, `review-batch-451-500.json` och rättelsefilerna. `api-write-readback.json`, QA-resultat och `tmx-update.json` innehåller verifieringsunderlag.


## Batch 301–350

50 rader jämfördes med den tidigare granskade PO-filen och verifierades mot Transifex-API. 48 rader matchade tidigare granskad källa och måltext exakt. Två måltexter hade ändrats sedan dess; båda granskades på nytt och livevärdena behölls. Inga API-skrivningar behövdes. Kvalitetskontrollerna gav inga fel eller skrivregelsträffar.


## Batch 351–400

50 rader radgranskades. 15 måltexter korrigerades och skickades till Transifex; alla 15 lästes tillbaka via API. Kontrollerna godkände PO-format, skrivregler och terminologikontroll utan fel eller varningar. Ett informativt lintresultat gäller att en ljudbuffertsträng börjar med en formateringskod medan den svenska versionen börjar med ordet ”Ljudbuffert”; platsmarkörerna stämmer. Källans avslutande skiljetecken och platshållare verifierades separat.


## Batch 401–450

50 äldre rader vars liveöversättning hade ändrats sedan den tidigare granskningen kontrollerades på nytt. Två formuleringar korrigerades och båda lästes tillbaka från Transifex. Kvalitetskontrollerna gav inga fel eller varningar. Skiljetecknet `…` används som typografisk motsvarighet till källans tre punkter i två menytexter.


## Batch 451–500

50 rader radgranskades mot aktuell POT och dokumentationen för SPU-samples. Sex fel eller svaga översättningar korrigerades och lästes tillbaka från Transifex. Korrigeringarna gäller avfrysning av minnesvärden, MIPS-fördröjningsplats, SPU-tonanslag/sample och etiketten för vytyp. `msgfmt --check` passerade; l10n-lint gav inga fel eller varningar, svlang hittade inga anglicismer eller skrivregelfel och Hunspell-träffar inspekterades. TMX-filen uppdaterades med de 50 granskade raderna utan nya dubbletter.


## Batch 501–550

50 rader radgranskades i källkodskontext. 13 måltexter korrigerades och lästes tillbaka från Transifex. Ändringarna omfattar cachelagring, spårposition, ISO-feltexter, filradering, GDB-spårning och programkodspatchar. `msgfmt --check` passerade; l10n-lint gav inga fel eller varningar, svlang hittade inga anglicismer eller skrivregelfel och Hunspell-träffar inspekterades.


## Batch 551–600

50 rader radgranskades. 13 måltexter korrigerades och lästes tillbaka från Transifex. Ändringarna omfattar kodpatchar, shadertermer, fixpunktstal, funktionsbrytpunkter, dolda ImGui-ID:n och Ghidra-importhjälp. `msgfmt --check` och l10n-lint passerade utan fel eller varningar; svlang hittade inga anglicismer eller skrivregelfel och Hunspell-träffar inspekterades.


## Batch 601–617 och status

De sista 17 raderna i API-snapshoten granskades mot grafikkontrollernas och ljudinställningarnas kontext. Tre tekniska formuleringar korrigerades och lästes tillbaka. `msgfmt --check`, l10n-lint, svlang och Hunspell-kontrollen genomfördes. Den aktuella snapshotens **1 277 av 1 277 rader** har nu individuell granskningsdokumentation eller en verifierad exakt matchning i den tidigare granskade PO-filen. Inga tomma översättningar eller ogranskade rader återstår i snapshoten från 2026-12-19.
