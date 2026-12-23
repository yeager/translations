# Home Assistant Core – aktuell Lokalise-granskning

Datum: 2026-12-23  
HA Core-källrevision: `454105a479c32624746b2b963a4a0a572799637b`  
Lokalise-snapshot: `2026-12-23T02:26:03.892174+00:00`

## Omfattning

Aktuell HA Core-källa genererade 71 250 strängvägar. Lokalise-exporten innehöll 81 178 poster. Full råreferensaudit hittade 20 403 referenskanter där aliasets svenska råtext matchar ägarens råtext exakt. 17 nya alias saknas i Lokalise-exporten; de är dokumenterade som käll-/exportgap och har inte fyllts med gissade värden. 203 källvägar saknas helt i Lokalise, två engelska källtexter avviker från aktuell Core-källa och 50 642 direkta, icke-tomma svenska strängar kunde tas med i linterunderlaget.

## Verktygsresultat

- `l10n-lint`: 50 642 poster, 0 fel, 2 665 varningar. De vanligaste är gränstecken och skiljetecken; dessa behöver bedömas i respektive UI-kontext.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang consistency`: inga inkonsekvenser i den exporterade katalogen.
- `svlang svengelska`: 38 möjliga anglicismer, bland annat produktnamn och tekniska termer; inte automatiskt ändrade.
- `hunspell-sv` utökad ordlista: 6 926 flaggade token efter filtrering av platshållare/markup. Resultatet innehåller många produktnamn, API-termer och giltiga tekniska sammansättningar och kräver kontextuell granskning.
- `swedish-tm`: tidigare HA-granskningsposter kontrollerades för Fressnapf och Forecast.Solar; TM-fynd behandlades som stöd, inte som ersättning för käll-/kontextkontroll.
- `swedish-foss-terminology`: linterterminologi granskas som förslag. Ingen automatisk global ersättning gjordes.

## Bedömda flaggor

- Fressnapf-exemplet på internationellt telefonnummer använder `+46` i svensk text i stället för källans tyska `+49`. Det lokaliserar exemplet till målgruppen och behåller internationellt format; siffrorna i `numeric-mismatch` är därför en falsk positiv.
- Generics `http://...` är ett protokollexempel. MQTT:s `http://` och `https://` står i kodmarkeringar i översättningen och `homeassistant://` bevaras. Theben Conexa-exemplet behåller `https://` och lokaliserar endast förklaringen till `[IP-adressen för din gateway]`. URL-varningarna är falska positiva.
- `Eco 40-60`-programnamn och övriga identiska produkt-/protokollnamn ska inte ändras enbart för att linter föreslår tankstreck eller rapporterar engelsk text.
- De tre radbrytningsposterna OwnTracks, HERE Travel Time och iZone granskades mot aktuell `strings.json`; kandidattexten följer Markdown-list-/styckeformat. Lokalise-värden har inte ändrats i denna genomgång.
- Två linterförslag om `spårare` gäller Home Assistant-entitetsbegreppet `device_tracker` och GPS-enheten, inte en issue tracker; termen behålls.
- Forecast.Solar-värdet ”otydligt” är begriplig svenska i fältbeskrivningen. Ingen ändring gjordes endast utifrån fuzzy-termförslaget ”luddig”.

## Ändringar och verifiering

Inga ändringar skrevs till Lokalise i denna omgång. Ingen ny svensk text eller referensalias skapades. Rapporten är en kopia av den lokala granskningen; den bevisar inte att kandidatvärden har sparats i Lokalise.
