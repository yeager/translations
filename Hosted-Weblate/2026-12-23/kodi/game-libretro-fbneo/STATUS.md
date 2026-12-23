# Kodi — game.libretro.fbneo (sv_se) — 2026-12-23

## Förkontroll

- Komponenten finns i det aktuella API-uttaget för Kodi add-ons: game; den är olåst. PO-format, engelsk källkod en_gb och arbetsflöde verifierades före nedladdningen.
- Kodi har `translation_review` aktiverat. Den aktuella add-on-versionen i `addon.xml.in` är `1.0.0.114`. GitHub har ingen publicerad Release-tag för repot; senaste push/commit är 2026-12-18, så källprojektet är aktivt.
- En fullständig engelsk och svensk PO-fil hämtades varsin gång i dag. Källkodens `resources/settings.xml`, komponentmetadata, komponentlista, projektstatistik, språkstatistik och release-/aktivitetskontroll finns i arkivet.
- Tidigare Kodi-granskningar i arkivet täcker `Kodi main` och `game.libretro.dosbox` från 2026-12-22; denna komponent hade inte granskats tidigare.

## Resultat

- Före: 3/120 översatta, 0 fuzzy, 0 Weblate-flaggade kontroller.
- Efter: 120/120 översatta, 0 fuzzy, 37 Weblate-flaggade kontroller.
- 117 nya översättningar och 2 rättade befintliga strängar. Den första importen accepterade 119/119 ändrade katalogposter. En efterföljande precisering av 9 poster accepterades separat.
- Alla 120 målsträngar lästes tillbaka via enhets-API:t; de matchar den lokalt granskade filen. Jag hämtade inte en andra fullständig PO-fil.
- Granskning krävs fortfarande enligt projektets arbetsflöde; importerade poster står som pending och 0 är godkända.

## Validering

- `msgfmt --check --statistics`: godkänd; 120 poster i full fil och 119 i första deltafilen.
- `l10n-lint --language sv --terminology` utan `--gtk`: 0 fel och 0 varningar för full fil och deltan; endast informativa flaggor för fyra oförändrade kontrollkombinationer och sökvägen som slutar på `/`.
- `svlang skrivregler`: inga skrivregelfel. `svlang svengelska`: en anglicismflagga för `patchar`; undantaget dokumenteras eftersom ordet är precist i ROM-/FOSS-sammanhang.
- Hunspell-undantag dokumenterade i `spelling-exceptions.md`.
- Kodi-TBX lästes in och XML-validerades (105 termposter). Inga direkta FBNeo-termer fanns i ordlistan. Terminologin stämdes av mot den tidigare granskade Kodi-huvudkatalogen.
- Egna jämförelser: 120/120 poster, `[CR]`, filnamn, URL, formatplatshållare och pluralstruktur bevarade. Den enda källampersanden är vanlig engelska konjunktion (`closing & starting`), inte en accelerator; den översattes till `stänga och starta`.

## QA-flaggor och blockerare

- API:t rapporterar 37 poster med felkontrollsflaggor efter importen. De berör `ROM`, `CPU`, `BIOS`, `DIP` och två knappkombinationer som avsiktligt behåller tekniska knappnamn. De granskade översättningarna är sakligt motiverade; inga flaggor har markerats som ignorerade eller rensats.
- API:t lämnar endast ut en boolesk `has_failing_check`, inte den enskilda kontrollens namn. Weblate-sidan stoppades av webbplatsens arbetsbevisutmaning. Därför återstår kontrollnamnen att inspektera i UI.
- Kodi har granskningsflöde aktiverat. Översättningarna är uppladdade som översättningar men väntar på godkännande av granskare.
- `swedish-tm`-kommandot finns inte lokalt. Weblates delade TM är aktiverat, men inga osäkra TM-förslag accepterades automatiskt.
