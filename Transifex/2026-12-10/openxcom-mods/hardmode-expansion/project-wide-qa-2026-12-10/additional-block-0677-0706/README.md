# OpenXcom Hardmode Expansion — alien units block

Datum: 2026-12-10  
Språk: svenska (`sv`), Hunspell med `sv_SE`  
Transifex-resurs: `o:openxcom:p:openxcom-mods:r:hardmode-expansion`

## Inskickat

25 tidigare tomma strängar mellan källposition 677 och 706 översattes och skickades till Transifex. Varje sträng lästes tillbaka exakt. API-förkontroll, uppladdningskvitto och readback finns med.

## Terminologi och kontroll

Namnen Cyberdisc, Sectopod och Chryssalid kontrollerades mot den svenska X-COM 1-termbasen på Transifex. Cyberdisc skrivs Cyberdisk på svenska; Sectopod och Chryssalid behålls. Holodrone följer den redan etablerade modtermen holodrönare. Terrorist i enhetsklassificeringen återges som terrorenhet. Referensvärdena finns i `terminology-reference-0677-0706.json`.

`msgfmt --check`, l10n-lint, svengelska och skrivregler passerade utan fel eller varningar. En separat QA-runda rättade också två tidigare medaljtexter så att Sectopod stavas som i grundspelets svenska termbas; båda värdena verifierades via API. Hunspell med `sv_SE` markerade bara egennamn och etablerade speltermer/sammansättningar.

PO och TMX finns här för återanvändning.
