# Transifex: aktiv svensk medlemsinventering och granskningsbatch

Datum: 2026-12-06

## Omfattning

Kontots svenska teammedlemskap matchades mot **191 projekt**. Inventeringen finns i `membership-project-inventory.json`. GNOME-namn fanns inte bland dessa projekt; inga GNOME-projekt ändrades.

En första, parallell resursstatusfråga omfattade 5 721 resurser men gav tidsgränsfel för 4 221 av dem och vissa svar var paginerade. Den räknas därför inte som en fullständig statusrapport. Resurser som ändrades här valdes från korta, fullständigt hämtade lucklistor och källtexten verifierades innan uppdatering.

## Inskickad batch

Totalt 86 strängar i 14 resurser/projekt: Azahar (8), Cyberduck (1), LibrePCB (3), Freedesktop shared-mime-info (9), Stellarium (10), VBA-M (6), Dolphin Emulator (10), Sphinx-kärnan (2), Flare (2), fyra deepin-resurser (25) och Vocaluxe (10). Alla API-uppdateringar svarade HTTP 200 och varje sträng lästes tillbaka exakt. Batcherna finns i `sv-reviewed-batch-20261206.json`, `sv-reviewed-batch-20261206-second.json` och `sv-reviewed-batch-20261206-third.json` och `sv-reviewed-batch-20261206-fourth.json`.

Kontroller: `l10n-lint` samtliga 86 poster, 0 fel och 0 varningar efter korrigering av tre skiljetecken; `svlang skrivregler` passerade; HTML/XML-markup och platshållare kontrollerades. `svlang check` flaggade tekniska egennamn och en lång HTML-infotext; dessa bedömdes manuellt. Hunspell-sv-träffar gäller egennamn och sammansättningar; de är arkiverade och har inte lagts till i ordlistan utan stöd. Lokala TM och den allmänna FOSS-termbanken slogs upp; kontextbundna val redovisas i JSON.

## Fortsättning krävs

Dessa batchar är **inte** en fullständig radgranskning av alla 191 projekt. Återstående projekt och felande resurser kräver en fullständig paginerad API-inventering och radvis granskning. Vocaluxe-batchen jämfördes mot arkiverad rapportdialoggranskning och avser senare, ändrade källsträngar. Tidigare arkiverade projekt jämförs före ändring för att undvika dubbelarbete.
