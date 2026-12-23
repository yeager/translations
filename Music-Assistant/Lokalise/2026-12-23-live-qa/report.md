# Music Assistant – live QA och verifierade ändringar

Datum: 2026-12-23. Källcheckouts: frontend `1523fd9`, mobile `999195c`, server `95fe104`.

## Lokalise- och lintöversikt

Live-snapshoten innehöll frontend 3 436, mobile 774, server 3 438 och desktop 182 poster. Inga poster var tomma, fuzzy eller unverified i den kontrollen. Full l10n-lint kördes på respektive Lokalise-katalog: frontend 3 436 poster, 0 fel/12 varningar; mobile 774, 0/8; server 3 438, 0/46 före rättningen; desktop 182, 0/0.

## Verifierade ändringar

- Nycklar `sort::track_artist_name` och `sort::track_artist_name_desc`.
- Före: `Spårartist` och `Spårartist (fallande)`.
- Efter: `Låtartist` och `Låtartist (fallande)`.
- Music Assistant frontend `src/translations/sv_SE.json` vid revision `1523fd9` anger exakt dessa svenska värden; de beskriver artistnamn som sorteringsfält för låtar, inte en spårare.
- Lokalise key IDs `908628925` och `908628926`, translation IDs `9361254330` och `9361254367`. API preflight kontrollerade källa, mål och ID innan PUT; GET-readback matchade båda exakt.
- Efter ändringen: frontend l10n-lint 3 436 poster, 0 fel/12 varningar; svlang skrivregler och konsistens passerar. Hunspell-sv flaggar `Låtartist`, men detta är en falsk positiv verifierad mot MA:s kanoniska svenska katalog.

## Hue Entertainment: verifierad ändring

- Nyckel: `provider.hue_entertainment.config_entries.brightness.description`
- Engelsk källa: `Overall light brightness (0-100).`
- Före: `Total ljusstyrka (0-100).`
- Efter: `Övergripande ljusstyrka (0–100).`
- Motiv: svenskt tankstreck i talintervall; terminologin följer den verifierade MA TM-posten för samma källa under LIFX Entertainment.
- Källkod: `music_assistant/providers/hue_entertainment/strings.json` vid serverrevision `95fe104`.
- Lokalise key ID `872966603`, translation ID `8833909677`.
- API preflight bekräftade nyckel, engelsk källtext, språk-ID och tidigare svenska text. PUT följdes av GET-readback som exakt matchade den nya texten.
- Efter ändringen: server l10n-lint 3 438 poster, 0 fel/45 varningar. svlang skrivregler: inga fel; svlang consistency: konsekvent; hunspell-sv utökad: inga flaggor på den ändrade texten.
- Swedish TM matchar källsträngen med `Övergripande ljusstyrka (0–100).` för LIFX Entertainment. Swedish FOSS Terminology stöder `ljusstyrka` som term; ingen separat terminologisk ersättning gjordes.

Övriga lintvarningar i katalogerna bedömdes som kontextberoende skiljetecken, formattering, lokala talformat eller produkt-/protokollnamn och ändrades inte automatiskt.
