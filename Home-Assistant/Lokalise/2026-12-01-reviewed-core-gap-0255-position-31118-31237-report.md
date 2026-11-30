# Home Assistant Core – granskning 0255-position-31118-31237

Datum 2026-12-01. Lokalise-råindex 31 118–31 237 (inte kvar-räkning).

## Omfattning och tidigare arbete

- Alla 120 poster jämfördes med livekällan, Lokalise och tidigare granskningar. Samtliga 120 hade tidigare radgranskats den 25 november i batcherna 31 097–31 216 och 31 217–31 336. Ingen nyckel har utelämnats eller granskats om utan anledning.
- Engelska källor var oförändrade. Två svenska mål skiljer sig från föregående snapshots: Google Drive `already_in_progress` och `missing_credentials`. Båda nuvarande översättningarna kontrollerades mot aktuell text och befintlig HA-terminologi och bedömdes som goda.
- 114 aktiva direkta strängar, 2 referenser och 4 äldre källvägar utan aktuell Core-nod. De fyra källsaknade posterna är tidigare dokumenterade och utelämnade ur verifierad TM.
- Ingen ny ändring föreslogs eller skickades. Alla 116 aktiva översättningar verifierades på nytt via Lokalise API; 0 tomma mål, 0 pluralposter och 0 platshållarmismatchar.
- Alla 2 referenser kontrollerades mot live-ägare (2 ägare), utan mismatch.
- svlang/Hunspell användes som stöd för kontrollen av ändrade poster; resultat sparat separat. Inga verktygsfiler eller ordlistor ändrades.
- TMX XML-validerad och utan duplicerade translation-ID:n: 64256 poster, SHA-256 `b14fbd4da0dcb7eddb254143cdcb0287e5634bc43739efa9ce87e65a3ba9b3bf`. 116 poster i detta spann återverifierades och uppdaterades med dagens spårbarhetsmetadata.

## Måltexter som ändrats efter tidigare snapshot

- `component::google_drive::config::abort::already_in_progress` — `This is already being configured. Finish the existing configuration before starting again.`: tidigare **Detta konfigureras redan. Slutför den befintliga konfigurationen innan du börjar igen.**, nu **Konfigurationen pågår redan. Slutför den innan du startar en ny.**. Ny formulering är korrekt i sammanhanget och behålls.
- `component::google_drive::config::abort::missing_credentials` — `The integration requires application credentials.`: tidigare **Integrationen kräver applikationsuppgifter.**, nu **Integrationen kräver autentiseringsuppgifter för program.**. Ny formulering är korrekt i sammanhanget och behålls.

## Äldre nycklar utan aktuell källnod

- `component::google_drive::config::abort::already_in_progress` — `This is already being configured. Finish the existing configuration before starting again.` → `Konfigurationen pågår redan. Slutför den innan du startar en ny.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::google_drive::config::abort::authorize_url_timeout` — `Timeout while generating an authorization URL.` → `Tidsgränsen överskreds vid generering av en auktoriserings-URL.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::google_drive::config::abort::missing_credentials` — `The integration requires application credentials.` → `Integrationen kräver autentiseringsuppgifter för program.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::google_drive::config::abort::no_url_available` — `No URL available. For information about this error, [check the help section]({docs_url})` → `Ingen webbadress är tillgänglig. [Se hjälpavsnittet]({docs_url}) för information om det här felet.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.

## Radspårning

Fullständiga nycklar, live-snapshot, historikmatchning, referensmål och readback-spår finns i JSON-underlagen bredvid rapporten.
