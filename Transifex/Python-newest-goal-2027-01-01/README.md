# Python newest, svenska

Pågående granskning i Transifex, 2027-01-01.

Ögonblicksbilden omfattade 75 535 översatta strängar. En separat API-hämtning visade 15 285 strängar utan svensk text. I de arkiverade batcherna har 14 349 övriga rader jämförts med källtexten och 6 124 tekniska referenser, kodexempel och notation kontrollerats för exakt överensstämmelse. Alla 20 473 har verifierats som granskade via API. Av dessa var 593 tidigare utan svensk text. Siffrorna använder mellanrum som tusentalsavgränsare. Fullständig granskning återstår.

Batchfilerna innehåller källtext, tidigare måltext och förslag. De komprimerade kvittenserna visar API-resultaten. Tekniska rader omfattar bland annat oförändrade kodidentifierare och kodexempel. Klassificeringen är delvis regelbaserad. De tre första tekniska referenserna verifierades separat och återfinns som redan granskade i batch 003.

Kontrollerna kördes mot den ursprungliga ögonblicksbilden före omgångens ändringar. l10n-lint, svlang, Hunspell, formatkontroll med msgfmt, strukturella kontroller och uppslag i svensk översättningsminnesdatabas och FOSS-terminologi användes. Nyöversättningarna kontrollerades också separat. Resultaten i checks.json är signaler för fortsatt granskning. Hunspell räknar ordlinjer, inte felaktiga strängar. Term- och minnesträffar bekräftar inte betydelsen. Källkod och Sphinx-referenser kan ge falska larm.

Se qa-619-, qa-621- och qa-623-filerna för respektive automatiska kontroller. Omgång 623 omfattar batch 622–623 samt tidigare reparerade rader. Automatiska larm har inte likställts med verifierade översättningsfel.
