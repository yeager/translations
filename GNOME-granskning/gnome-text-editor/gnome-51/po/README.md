# GNOME Text Editor — gnome-51/po

- **Damned Lies:** [GNOME Text Editor, gnome-51, svenska](https://l10n.gnome.org/vertimus/gnome-text-editor/gnome-51/po/sv/)
- **Status kontrollerad:** 2026-12-04 via Damned Lies API och aktivitetssidan.
- **Aktuell POT:** aktivitetssidan visade senaste POT uppdaterad 2026-12-03. Katalogen innehåller 288 aktiva strängar; den nedladdade POT-filen har 288 poster.
- **Status före granskning:** 288 översatta, 0 luddiga, 0 oöversatta.
- **Status efter granskning:** 288 översatta, 0 luddiga, 0 oöversatta; 288 av 288 rader granskade.
- **Ändringar:** 0 nya översättningar, 69 befintliga översättningar rättade. 230 identiska texter återanvänder nyligen radgranskade motsvarigheter från `main`; övriga texter granskades mot aktuell PO/POT och GNOME:s svenska TM. Alla 288 rader finns i [granskningsloggen](review-audit.tsv).
- **Terminologi:** `Indragstyp`, `Indragsbredd`, `textsnutt`, `Tabb` och `Textredigerare` används konsekvent. `Last-Translator` är `Daniel Nylander <gnome@danielnylander.se>`; det befintliga kontaktfältet för svenska teamet och översättarkrediterna bevarades.

## Validering

- `msgcmp` mot aktuell POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference latest.pot --glossary glossary.tsv` (utan `--gtk`): 0 fel och 1 dokumenterad varning. Varningen gäller identiska svenska pluralformer för `About %u year(s) ago`; båda formerna blir naturligt `För ungefär %u år sedan`. Tolv informationsnotiser gäller flyttade acceleratormarkörer; 50 acceleratorer kontrollerades och alla mnemonic-bokstäver är ASCII. Inga `_å`, `_ä` eller `_ö` används.
- Egen kontroll av PO/POT-nycklar, pluralformer, platshållare, markup, URL:er, radbrytningar och acceleratorantal: 0 avvikelser.
- `hunspell -d sv_SE -l`: 31 unika träffar granskades; samtliga är tekniska identifierare, korrekta sammansättningar/böjningar eller fragment som uppstår när Hunspell delar acceleratortexter. Se [undantagslistan](hunspell-undantag.md) och [rålistan](hunspell-unknown.txt). Inga felstavningar återstår.

## Inskickningsstatus

Ingen ändring har skickats till Damned Lies. Livekontroll 2026-12-04 bekräftar 288 översatta, 0 fuzzy och 0 oöversatta strängar; gnome-51/po har inga aktuella åtgärder. Aktivitetssidan varnar samtidigt för pågående aktivitet för samma modul i `main` och anger att endast en gren ska ha aktivitet åt gången. Inskickningen ligger därför kvar i kön tills aktiviteten i `main` har avslutats. [Aktivitetssida för gnome-51](https://l10n.gnome.org/vertimus/gnome-text-editor/gnome-51/po/sv/) · [pågående main-aktivitet](https://l10n.gnome.org/vertimus/4932/1332/112/).
- **GNOME-TM:** 283 unika översatta källmålpar lades till under `gnome:reviewed/gnome-text-editor/gnome-51/po` och verifierades i den uppdaterade TMX-filen. Tre identiska källtexter med samma översättning slogs ihop i TM; den katalogspecifika översättarkrediten undantogs. Resultat: [TM-uppdateringsrapport](tm-update-report.json).
