# OpenXcom Hardmode Expansion — projektövergripande svensk kontroll

Datum: 2026-12-10
Språk: svenska (`sv`), stavningskontroll med Hunspell `sv_SE`
Transifex-resurs: `o:openxcom:p:openxcom-mods:r:hardmode-expansion`

## Aktuell omfattning

API-snapshoten innehöll 1 685 strängar: 827 med svensk måltext och 858 tomma. Den fullständiga måltexten och den aktuella listan över tomma poster finns som gzip-komprimerade JSON-filer.

## Projektomfattande kontroller

- `msgfmt --check`: 827 översatta meddelanden.
- `l10n-lint --language sv --terminology --skip-checks duplicate`: 0 fel och 0 varningar. En informationsnotering om talet `3.6` beror på att den engelska källan skriver nivåerna `3,6,9, and 12` utan mellanslag. Den svenska måltexten har nivåerna `3, 6, 9 och 12`. Två identiska engelska/svenska värden är ortnamnen Salt Lake City och Dar es Salaam.
- `svlang svengelska`: inga träffar.
- `svlang skrivregler --enable-interpunktion`: inga fel.
- Hunspell kördes med `sv_SE`. Resultatlistan innehåller egennamn, X-COM-termer, fiktiva namn och svenska sammansättningar; granskade relevanta ord behölls när de är korrekt bildade.

## Rättelser skickade till Transifex

Efter helkontrollen rättades 11 måltexter. Ändringarna åtgärdar bland annat ett saknat `50 %`, en efterföljande blank, felaktig särskrivning i ”basförsvarsuppdrag”, otydliga uppgraderingsnamn och onaturliga medaljtexter. Varje post jämfördes med sitt tidigare API-värde före PATCH och lästes tillbaka efteråt. Föregående och nya värden, PO/TMX-delta och API-kvitton finns här.

Tre batchar med sammanlagt 75 andra tomma kandidater kontrollerades enskilt under arbetet. De hade redan hunnit fyllas i Transifex när de skulle skickas in och skrevs därför inte över. API-förkontrollerna är sparade som `preflight-skipped-*.json`.
