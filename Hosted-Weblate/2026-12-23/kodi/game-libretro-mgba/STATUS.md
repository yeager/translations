# Kodi — game.libretro.mgba (sv_se) — 2026-12-23

## Förkontroll

- Komponenten är olåst och finns i dagens fullständiga komponentlista för Kodi add-ons: game. Källspråket är en_gb, filformatet PO, projektets granskning är aktiverad.
- Före: 13/75 översatta enligt Weblate, 0 fuzzy, 0 felkontrollsflaggor. Katalogexporterna innehöll 7 inaktuella poster; dessa lämnades oförändrade.
- Aktuell upstream-version: `0.11.0.63` i `addon.xml.in`. Ingen GitHub Release är publicerad; senaste commit är 2026-12-18, så projektet är aktivt.
- Full engelsk och svensk PO hämtades en gång var i dag. `settings.xml`, `addon.xml.in`, API-komponentlistan, metadata och statistik sparades.

## Resultat och uppladdning

- 62 nya översättningar och 10 rättningar av befintlig svenska skickades som delta. API:t accepterade 72 av 73 poster och hoppade över `Addon Summary`, som är skrivskyddad (state 100).
- Efter: Weblate visar 75/75 (100%), 0 fuzzy, 0 felkontrollsflaggor. Enheten `Addon Summary` räknas av servern som read-only/översatt trots att dess måltext är tom; 74 aktiva poster har faktisk svensk text.
- Alla 75 aktiva enheter hämtades genom units-API:t efter import. Deras måltexter matchar den lokalt granskade filen; inga mismatchar. Ingen andra fullständig PO-export gjordes.
- 72 importerade översättningar väntar på granskning; 0 är godkända. Detta följer projektets granskningsflöde.

## Validering

- `msgfmt --check`: inga katalogformatfel. Deltafilen innehåller 72 översatta poster. Fullfilen visar 74 översatta och en olokaliserbar read-only-post.
- `l10n-lint --language sv --terminology` utan `--gtk`: effektiv deltafil har 0 fel. Fullfilens enda fel är den tomma read-only-posten `Addon Summary`; 20 varningar är 19 numeriska procentetiketter (`5%`–`95%`) och en engelsk `e.g:`-kolon som naturligt återges med `exempelvis`.
- `svlang skrivregler`: rent. `svlang svengelska`: inga anglicismer. Hunspell-undantag dokumenterade.
- Kodi-TBX XML parsades (105 poster); `Video`, `Audio` och `CPU` kontrollerades. Egna jämförelser bekräftade 75 aktiva käll-/målnycklar, oförändrade procentvärden och inga saknade platshållare, URL:er eller pluralstrukturer. Ampersanden i `Input & Auxiliary Devices` är en engelsk konjunktion, inte en accelerator, och översattes med `och`.

## Blockerare

- `Addon Summary` är read-only i Weblate och kan inte översättas med komponentens PO-uppladdning. Importen hoppade över den utan att ändra servern.
- Lokal `swedish-tm`-kommandorad saknas. Weblates delade TM är aktiverat, men inga osäkra träffar accepterades automatiskt.
