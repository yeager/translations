# Nextcloud Activity — radgranskning

Granskade samtliga 113 svenska poster via Transifex API. Alla måltexter, källtexter och pluralformer återlästes efter inlämning. Fem öppna poster rättades och återlästes. Sex föreslagna rättelser gäller poster som redan är granskade; Transifex avvisade uppdateringen med 403 eftersom översättarrollen inte får ändra granskade poster. De sex målen lämnades orörda, och förslagen finns kvar i JSON-underlaget. Övriga 102 poster bedömdes som korrekta och lämnades oförändrade.

| Antal | Resultat |
|---:|---|
| 113 | Rader granskade och återlästa |
| 5 | Översättningar rättade i Transifex |
| 6 | Förslag låsta av befintlig granskningsstatus |
| 102 | Oförändrade efter granskning |

Granskningsflaggor bevarades; översättarrollen kan inte sätta `reviewed=true`.

Låsta mål: Settings have been updated., By others, By you, Activity, No activity yet, No more events to load.

QA: `msgfmt --check` passes; `svlang` reports no anglicisms, writing-rule issues, or consistency issues. `l10n-lint` found no errors and one warning on the already-reviewed, permission-locked “No more events to load” string; its proposed correction is retained in JSON but was not submitted. The start-boundary info on `{from} to {to}` is required for idiomatic Swedish word order.
