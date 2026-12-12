# Terminologigranskning

Granskningen använde `swedish-foss-terminology` och `swedish-tm` som referenser, med kontroll mot källtext och wxWidgets-sammanhang. PrusaSlicers egen ordlista gäller appkatalogen och har inte applicerats på beroendets systemdialoger.

Termer och beslut:

- `Corner radius` → `hörnradie` (terminbankens etablerade term).
- `Opacity` → `opacitet`.
- `Backslash` → `omvänt snedstreck`.
- `Tab` i tangentnamn → `Tabb`/`tabulator`; textens `tab position` är `tabbstopp`.
- `Delete` → `Ta bort` där det är en åtgärd; namn på fysiska tangenter behåller tangentbeteckningen.
- `Unindent` → `Minska indrag`, eftersom strängen anger kommandot för att minska textens indrag.
- Skuggkontroller använder konsekvent `skugga`, `oskärpeavstånd`, `opacitet` och `spridning`.
- Windows- och Mac-kodsidornas identiteter och kodnummer har bevarats; en felaktig CP 1251-märkning rättades till CP 866 enligt källan.

Katalogen kompileras med formatkontroll. Alla platshållare i fuzzy posterna har matchats mot källtexten.

Efterkontrollen rättade också `parenthesis` → `parentes`, `init` → `initiera` och `coercing` → `typkonvertering` enligt respektive källkontext.
