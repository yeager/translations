# Avstämning av källor 2026-12-29

Weblate-underlaget jämfördes med källfilerna på respektive GitHub-gren. Exakta commit-id:n och nycklar finns i upstream-differences-412.json. Detta är en separat kontroll. Inga nya upstream-nycklar har importerats till Weblate.

| Komponent | Weblate | Upstream | Endast upstream | Endast Weblate | Ändrad källtext |
|---|---:|---:|---:|---:|---:|
| Abstract Play gameslib-results | 800 | 947 | 147 | 0 | 2 |
| Meadowboard web | 2323 | 3112 | 791 | 2 | 10 |
| Rotorflight Configurator | 2105 | 3777 | 1699 | 27 | 169 |

Rotorflight jämförs på meddelandenas nycklar. Beskrivningsmetadata räknas inte som meddelanden.

Abstract Play har ett separat lokalt svenskt JSON-utkast med 947 källnycklar. De 149 nya eller ändrade nycklarna fick 141 unika manuellt formulerade texter och två återanvända översättningar. Äldre oförändrade nycklar återanvändes. Platshållare kontrollerades för alla nycklar. Det är ett utkast med kontextberoende speltermer som bör kontrolleras i gränssnittet.

Kontrollerna omfattade msgfmt, svlang, hunspell-sv, l10n-lint, svensk FOSS-terminologi och 268 TMX-filer samt PO-minnen. Lint gav noll fel och en varning om upprepad platshållare i en storlek. Stavnings- och termträffar omfattar också platshållare och speltermer. Inga exakta TM-träffar i det fullständiga urvalet. Automatiska resultat visar inte att alla formuleringar är semantiskt korrekta.

Meadowboard och Rotorflight har endast nyckelavstämning här. Deras tidigare Weblate-utkast och aktiveringshinder redovisas i slutkontroll-411. Ingen ny aktivering eller uppladdning har gjorts i denna avstämning.
