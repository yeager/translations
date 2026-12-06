# Transifex: aktiv svensk medlemsinventering och granskningsbatch

Datum: 2026-12-06

## Omfattning

Kontots svenska teammedlemskap matchades mot **191 projekt**. Inventeringen finns i `membership-project-inventory.json`. GNOME-namn fanns inte bland dessa projekt; inga GNOME-projekt ändrades.

En första, parallell resursstatusfråga omfattade 5 721 resurser men gav tidsgränsfel för 4 221 av dem och vissa svar var paginerade. Den räknas därför inte som en fullständig statusrapport. Resurser som ändrades här valdes från korta, fullständigt hämtade lucklistor och källtexten verifierades innan uppdatering.

## Inskickad batch

Totalt 49 strängar i åtta resurser: Azahar (8), Cyberduck (1), LibrePCB (3), Freedesktop shared-mime-info (9), Stellarium (10), VBA-M (6), Dolphin Emulator (10) och Sphinx-kärnan (2). Alla API-uppdateringar svarade HTTP 200 och varje sträng lästes tillbaka exakt. Batcherna finns i `sv-reviewed-batch-20261206.json` och `sv-reviewed-batch-20261206-second.json`. Strängarna är sparade i `sv-reviewed-batch-20261206.json`.

Kontroller: `l10n-lint` 31 + 18 poster, 0 fel och 0 varningar; `svlang skrivregler` passerade; HTML/XML-markup och platshållare kontrollerades. `svlang check` gav 8/10 och flaggade en lång infotext samt tekniska egennamn; dessa bedömdes manuellt. Hunspell-sv-träffar i sammansatta facktermer/varumärken är arkiverade i `spell-input.txt`/målraderna och har inte lagts till i ordlistan utan stöd. Lokala TM och den allmänna FOSS-termbanken slogs upp; kontextbundna val redovisas i JSON.

## Fortsättning krävs

Detta är en första batch och **inte** en fullständig radgranskning av alla 191 projekt. Återstående projekt och felande resurser kräver en fullständig paginerad API-inventering och radvis granskning. Tidigare arkiverade projekt jämförs före ändring för att undvika dubbelarbete.
