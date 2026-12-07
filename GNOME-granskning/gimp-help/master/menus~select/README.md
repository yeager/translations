# GIMP Help — master — menus~select — svenska

- GNOME-aktivitet: [menus~select](https://l10n.gnome.org/vertimus/gimp-help/master/menus~select/sv/).
- Senaste POT hämtades igen 2026-11-28; POT-huvudet anger 2026-11-24 22:41 UTC. SHA-256 finns i api-current.json.
- Aktuell svensk Damned Lies-fil före granskningen: 12 översatta, 22 fuzzy, 255 oöversatta av 289 poster.
- Slutlig lokal fil: 289 poster utan fuzzy eller tomma översättningar. Av dessa är 251 användarvisade texter och 38 @@image:-referenser som källan uttryckligen markerar som oanvända. Bildreferenserna kopierades exakt från aktuell POT; de är metadata, inte översatt text.
- De 89 strängar vars källtext var identisk med den nyligen granskade 2026-11-23-versionen återanvändes utan ny granskning, med undantag för 15 tydliga termjusteringar mot aktuell GIMP-terminologi (bland annat Bana, Förstora och Ludd). De 162 övriga användarvisade strängarna radgranskades mot senaste POT.
- Förändringar jämfört med aktuellt Damned Lies-original: 226 tidigare tomma användartexter ifyllda, 13 användartexter avfuzzy-markerade och granskade, 2 befintliga översättningar korrigerade, samt 38 bildmetadatareferenser synkroniserade. Av de 226 tomma texterna är 89 återanvända från den nyligen granskade filen.
- Last-Translator: Daniel Nylander <gnome@danielnylander.se>.
- Terminologi kontrollerades mot GIMP:s aktuella svenska gränssnitt och GNOME-TM. GIMP-termerna inkluderar markering, bana, luddning, snabbmask, flytande markering och kantutjämning.

## Validering

- msgcmp --use-fuzzy: aktuell POT och PO har samma 289 aktiva poster.
- msgfmt --check --check-format: godkänd; 289 poster ifyllda, inklusive de 38 källmarkerade metadatareferenserna.
- l10n-lint --language sv: 0 fel och 0 varningar. Kvarvarande notiser är enbart informativa gränsskillnader kring DocBook-markup och procenttecken.
- Egen kontroll: 0 skillnader i platshållare, DocBook-taggar, radbrytningar eller acceleratorantal; samtliga bildreferenser matchar senaste POT.
- Hunspell-sv-skriptet finns inte i miljön. Svenska ordlistan sv_SE kördes med hunspell; undantag och råa ordlisteträffar finns i hunspell-undantag.md och hunspell-unknown.txt.

## GNOME-inskick

Aktivitetssidan visar att katalogen redan har skickats in och sammanfogats: 289/0/0 den 2026-11-14. En ny uppladdning gjordes inte. Den aktuella API-statistiken visar fortfarande 12/22/255 och verkar ligga efter aktivitetshistoriken; uppladdningen dupliceras inte.
