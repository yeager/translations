# OpenXcom Hardmode Expansion — kontroll av poster 76–113

Datum: 2026-12-10
Språk: svenska (`sv`; svensk Hunspell-ordlista `sv_SE`)
Resurs: `o:openxcom:p:openxcom-mods:r:hardmode-expansion`

## Resultat

De 25 posterna som först valdes ut som tomma hade alla fått svensk måltext när de lästes om en och en från Transifex. Ingen text laddades upp och inga befintliga översättningar ändrades. Läsresultaten finns i `preflight-appearance-0076-0113.json`; jämförelsen av måltexterna finns i `skipped-already-translated-appearance-0076-0113.json`.

En ny fullständig hämtning av resursen (1 685 poster) räknade 998 faktiskt tomma måltexter. Den fullständiga aktuella listan och snapshoten lagras separat som komprimerade JSON-filer i arkivet. Transifex filtret för oöversatta strängar har tidigare visat inaktuella uppgifter; räkningen bygger därför på måltexten i varje post.

Ett svenskt förslag till de 25 kontrollerade posterna sparas i PO/TMX-format för granskningsspår, men skickades inte in eftersom alla poster redan var översatta. Föreslagen text ska inte användas för att skriva över Transifex-innehåll.

## Kvalitetskontroller av förslaget

- `msgfmt --check`: 25 översatta meddelanden.
- `l10n-lint --language sv --terminology`: inga problem.
- `svlang svengelska`: inga svengelska uttryck.
- `svlang skrivregler --enable-interpunktion`: inga skrivregelfel.
- Hunspell kördes med `sv_SE`. Träffarna är sparade; de omfattar namn, speltermer och sammansättningar som behöver bedömas i spelets sammanhang.
- Platshållare, styckemarkörer, antal punktlistor och numeriska värden kontrollerades i källan och förslagen.

## Kvar

Nästa arbete ska utgå från `transifex-full-live-after-appearance-0076-0113.json.gz` och `untranslated-live-after-appearance-0076-0113.json.gz`, inte från äldre listor eller Transifex filtret för oöversatta strängar.
