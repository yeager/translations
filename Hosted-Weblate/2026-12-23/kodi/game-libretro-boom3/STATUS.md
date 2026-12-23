# Kodi game.libretro.boom3 — svensk status (2026-12-23)

## Förhandskontroll

- Projekt `Kodi add-ons: game`, komponent `game.libretro.boom3`; filformat PO, komponenten var olåst vid förhandskontrollen.
- Projektet har `translation_review=true`; ändringen ska inte självgranskas eller godkännas av översättarkontot.
- Källfil, svensk serverfil, projekt-/komponentmetadata, statistik, komponentlista, inställningskontext och releasekontroll sparades före arbetet.
- Add-on-version i `addon.xml.in`: `1.5.0.41`. GitHub saknar en publicerad release (latest-release-endpoint gav 404); senaste commit i repot är 2026-12-19, commit `25175ff1a047a1d2e031767ae2a06690331b8e60`.

## Lokalt resultat

| Mätvärde | Weblate före | Granskad lokal fil |
| --- | ---: | ---: |
| Aktiva strängar | 282 | 282 |
| Översatta | 250 | 282 |
| Oöversatta | 32 | 0 |
| Fuzzy | 0 | 0 |
| Felande Weblate-kontroller | 14 | eftervärde ej tillgängligt |

Ändringsfilen innehåller **57 strängar**: **32 nya översättningar** och **25 rättelser** av befintlig svenska. Fem inaktuella poster har lämnats orörda. Den granskade filen täcker samtliga 282 aktiva källsträngar. Inga ändringar har skickats till Weblate ännu.

Rättelserna omfattar bland annat sparfilsbeskrivningen för fast bildfrekvens, formuleringar för HDR-glöd och högdagrar, ACES/Filmic-beskrivningar, etiketter för kurvans skuggdel och dimvolymer, tekniska förklaringar om rendering samt ett tidigare osynligt mjukt bindestreck. `reviewed.diff` visar hela granskade filen; `delta-upload.po` innehåller enbart ändrade strängar.

## Validering

- `msgfmt --check`: hela filen och deltafilen passerar.
- `l10n-lint --language sv --terminology`: deltafilen har 0 fel och 0 varningar. Informativa träffar gäller `0.002` → `0,002` i löptext och två oförändrade tekniska NVIDIA-valvärden.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang svengelska`: två motiverade API-termer kvar, `vertex` och `transform feedback`.
- `hunspell -d sv_SE`: 211 okända ordformer finns listade i `hunspell-unknown-reviewed.txt`; motiveringar och grupper finns i `TERMINOLOGY.md`.
- Egna jämförelser av platshållare, markup, URL:er, radbrytningar, pluralformer och ampersand/acceleratorer: 57/57 ändrade strängar godkända.
- Lokal TM gav `Frame Rate` → `Bildfrekvens`. TBX-filen granskades men saknade direkt motsvarighet för renderer-, HDR- och shadertermerna.

## Blockerare

Tokenen användes inte för uppladdning efter säkerhetsincidenten och tokenrotation är inte bekräftad. En ny anonym API-förfrågan 2026-12-23 returnerade HTTP 429 med 82 320 sekunders spärrtid. Weblate-webbläsaren är fortfarande utloggad. En aktuell läsning av komponentöversikten visar att den engelska komponenten nu har 287 strängar och 49 kontrollflaggor, medan det sparade svenska underlaget var 282 strängar med 14 flaggor. Det innebär att den gamla deltafilen inte ska skickas innan aktuell fil och statistik har lästs in igen. Därför saknas serverns aktuella QA-detaljer och statistik efter uppladdning. Se `API_BLOCKER.md`, `API_BLOCKER-response.txt` och `../anonymous-api-probe.body`.

Nästa steg efter tokenrotation och när API-spärren hävts: hämta aktuell status/statistik och nya fullständiga käll-/svenska PO-filer (dagens tidigare exporter får inte återanvändas som aktuella), granska om de fem nytillkomna källsträngarna ändrar deltafilen, skicka en uppdaterad delta, läsa tillbaka ändringarna och dokumentera serverns eftervärden. Godkännande lämnas åt en separat granskare eftersom projektet kräver granskningsflöde.
