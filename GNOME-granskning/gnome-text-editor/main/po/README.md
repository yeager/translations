# Textredigerare — main/po

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gnome-text-editor/main/po/sv/>
- Aktuell POT: 292 aktiva poster. Den hämtade svenska katalogen hade 6 oöversatta och 4 fuzzy-poster; den granskade filen har 0 oöversatta och 0 fuzzy.
- Granskning: alla 292 poster är radgranskade. Sex tomma poster har översatts, 52 tidigare översatta poster har rättats och fyra fuzzy-poster har granskats, fått uppdaterad text och markerats som färdiga. Totalt ändrades 62 svenska textposter.
- Acceleratorer: inga `_ä`, `_å` eller `_ö`; acceleratorerna använder ASCII-bokstäver.
- Validering: `msgfmt --check` och `l10n-lint --check --language sv` utan fel. Aktuell POT och granskad katalog har samma uppsättning aktiva nycklar; pluralformen för `%u` har kontrollerats separat.
- Hunspell: tekniska identifierare och avsiktliga förkortningar är manuellt kontrollerade undantag, bland annat `GtkSourceView`, `NSURL`, `NULL`, `ILCreateFromPath`, `LF`, `CR`, `UTF-8`, `editorconfig` och kommandoflaggan `--ignore-session`. Fragment som uppstår när Hunspell delar acceleratorsträngar ignoreras.
- GNOME-inskick: uppladdad till Damned Lies 2026-11-23 efter reservation, med kommentaren `Granskad och klar` (`{"result":"OK"}).

## Korrigering av kommandoradsmetavariabler (2026-11-24)

- 1 befintlig sträng korrigerad: beskrivande kommandoradsargument översatta till svenska.
- Validering: `msgfmt --check`; `l10n-lint`-regeln `metavariable-translation` ger inga kvarvarande träffar i de 295 granskade huvudgrenarnas kataloger.
- Ändringen är lokal och har inte skickats till GNOME.

## Uppföljning och inskickning (2026-11-27)

Den 2026-11-24 rättades en kommandoradsmetavariabel efter uppladdningen 2026-11-23. Den uppdaterade filen granskades igen mot aktuell POT från Damned Lies; POT-hash är `e6c5db34c5246339b15c566972bc138261115c2e820a8d4082155c7c63b3a1e7`. Alla 292 aktiva poster matchar, och katalogen har 0 fuzzy och 0 oöversatta poster.

Uppladdad 2026-11-27 kl. 21:20 UTC efter reservation med kommentaren `Granskad och klar`. Damned Lies aktivitet 1582107 visar 292/0/0. Den nedladdade sammanslagna PO-filen `gnome-text-editor.main.sv.merged-1582107.po` matchar den granskade filen post för post.

Validering: `msgcmp` och `msgfmt --check --check-format` godkända. `l10n-lint` ger 0 fel och 1 varning om identiska pluralformer för `About %u year(s) ago`; identiskt `år` är korrekt på svenska i singular och plural. Acceleratorerna använder ASCII-bokstäver; gränsnotiserna gäller giltigt flyttade acceleratorer.

- Hunspell: `hunspell-unknown.txt` innehåller stavningslexikonets okända token från den aktuella granskade filen. Träffarna är kontrollerade: tekniska namn/flaggar och svenska sammansättningar, acceleratorfragment samt i Ptyxis den avsiktliga fontprovstexten `hwila` (pangram med bokstaven w). För GNOME Text Editor är pluralvarningen för `år` dokumenterad; samma form är korrekt på svenska.


## Lokal granskning 2026-12-03

- Aktuell GNOME-katalog: [gnome-text-editor/main/po](https://l10n.gnome.org/vertimus/gnome-text-editor/main/po/sv/). Damned Lies API hämtades 2026-12-03 kl. 18:32 UTC och rapporterade 282 översatta, 4 fuzzy och 6 oöversatta av 292.
- Aktuell POT skapades 2026-12-02 kl. 18:20 UTC. Dess 292 källnycklar är oförändrade från POT hämtad 2026-11-27; endast källhänvisningar och datum har ändrats. Källkodens `main`-commit var `40e0b21807ce3e4f9f76f15054d3f1977e79e47e`.
- Hela katalogen omfattar 292 rader. De 282 redan översatta posterna bygger på den fullständiga granskningen 2026-11-27; alla 292 POT-nycklar jämfördes igen. De 6 tomma posterna översattes och 4 fuzzy-poster verifierades.
- 62 aktiva PO-poster skiljer sig från den hämtade katalogen: 6 nya översättningar, 4 fuzzy-poster lösta och 52 befintliga översättningar rättade.
- Formuleringarna för booleska inställningar använder nu det idiomatiska `Om … ska …`. `Indentation Style` heter `Indragstyp`, eftersom valet gäller blanksteg eller tabbar. Terminologin finns i [GNOME-listan](../../../TERMINOLOGI.md).
- `Last-Translator` är `Daniel Nylander <gnome@danielnylander.se>`.
- `msgfmt --check --check-format` och `msgcmp` passerar. Egen kontroll av POT-nycklar, platshållare, plurala platshållare, markup, URL:er, radbrytningar och acceleratorantal gav 0 avvikelser. Inga nordiska acceleratorer förekommer.
- `l10n-lint --language sv --reference … --glossary glossary.tsv`: 0 fel och 1 varning. Varningen gäller identiska pluralformer för `år`, vilket är korrekt på svenska. Informationsnotiserna gäller flyttade acceleratorer; de markerade bokstäverna är ASCII. `l10n-lint` kördes utan `--gtk`.
- `hunspell -d sv_SE -l` flaggade 20 unika tekniska namn, identifierare eller korrekta sammansättningar/böjningar. Varje post är granskad och dokumenterad i [hunspell-undantag-2026-12-03.md](hunspell-undantag-2026-12-03.md); rålistan finns i `hunspell-unknown-2026-12-03.txt`.
- `gitleaks` skannade granskningsunderlaget och hela GNOME-TM-filen; inga läckor hittades. CSRF-formulärvärden i sparade aktivitetssidor är borttagna.
- GNOME TM innehöll redan alla 292 enheter. Sju granskade terminologi-/stiländringar skrevs över i `sv-gnome.tmx` under projektet `gnome:reviewed/gnome-text-editor/main/po`; TMX-filen parsades om och de nya målen verifierades. Ändringslogg: [gnome-tm-update-2026-12-03-gnome-text-editor.json](../../../gnome-tm-update-2026-12-03-gnome-text-editor.json).
- API och aktivitetssida hämtades igen kl. 18:52 UTC efter granskningen; status och statistik var oförändrade (282/4/6).

Uppdateringen skickades därefter till Damned Lies 2026-12-03 med kommentaren `Granskad och klar` (åtgärd 1583614). Aktivitetshistoriken anger att den sammanslagna filen var 292/0/0; den aktuella PO-filen från tjänsten visade dock fortfarande 282/4/6 vid nästa kontroll.

## POT- och statuskontroll — 2026-12-04

- Damned Lies aktivitetssida kontrollerad idag. Senaste POT har 292 poster, SHA-256 `82109b43a8f9b7c192d1049c19946ecd5159b429f95a7e55eaf5a985f1f3709d`. Den aktuella PO-filen från tjänsten är 282/4/6 (4 fuzzy och 6 oöversatta); vår granskade fil matchar POT-nycklarna och är 292/0/0. Ingen ny textändring behövdes i den här kontrollen.
- `msgfmt --check --check-format` och `msgcmp --use-fuzzy` godkända. `l10n-lint --language sv --reference` kördes utan `--gtk`: 0 fel, 1 varningar och 12 informationsnotiser. Varningen gäller den korrekta svenska pluralformen `Ungefär %u år sedan`; informationsnotiserna gäller flyttade ASCII-acceleratorer.
- Hunspell-SV kördes med markup och acceleratorunderstreck borttagna. 24 flaggade token granskades; de är dokumenterade tekniska namn, Mallard-metadata eller korrekta svenska sammansättningar. Rålista: `hunspell-unknown-2026-12-04-refresh.txt`.


## Damned Lies-status — 2026-12-04

- Senaste POT och granskningsfil har samma 292 aktiva nycklar; den granskade filen är 292/0/0.
- Filen skickades 2026-12-03 med `Granskad och klar` (åtgärd 1583614). Aktivitetshistoriken visar den kompletta sammanslagna filen, men den aktuella PO-endpointen returnerar fortfarande 282/4/6. Status är därför blockerad tills live-filen återspeglar den sammanslagna katalogen.
- Kvar att radgranska lokalt: **0**. Kvar öppna i Damned Lies live-statistik: **10** (4 fuzzy, 6 oöversatta).
