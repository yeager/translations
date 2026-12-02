# ViCare: uppföljning av tre kategorinamn

Kontrollerad 2026-12-02 mot Home Assistant Core `dev` (`868dc22499588e431ccde2abd2a56cd4ae1086f8`), Lokalise-radrapporten `2026-12-02-untranslated-missing-swedish-42/report.md`, integrationens `strings.json`, `sensor.py`, testdata samt sökbara Viessmann-dokument.

## Resultat per fullständig nyckel

### `component::vicare::entity::sensor::burner_stops_temperature_monitor_ionization_comparison::name`

- Källa: `Burner stops by ionization comparison`
- Sparad svenska: `Brännarstopp vid jämförelse mellan temperatursensor och jonisering`
- Källkod: räknaren läses som `getBurnerStopsAll("temperatureMonitorIonizationComparison")`; testfixturen innehåller separata `AllStops`- och `LastStops`-räknare.
- Bedömning: API-identifikatorn stödjer en direkt översättning, men tillgängliga Viessmann-dokument beskriver inte vad jämförelsen faktiskt avser. Det går därför inte att belägga att temperatursensor uttryckligen ingår i just denna felkategori. Behåll nuvarande formulering som provisorisk och markera kategoriinnebörden osäker.

### `component::vicare::entity::sensor::burner_stops_safety_shutdown_error_shutdown::name`

- Källa: `Burner stops by error shutdown`
- Sparad svenska: `Brännarstopp vid felutlöst avstängning`
- Källkod: räknaren läses som `getBurnerStopsAll("safetyShutdownErrorShutdown")`; testfixturen har en egen räknare skild från `safetyShutdown`.
- Bedömning: separat API-kategori bekräftad, men ingen leverantörskälla hittades som förklarar skillnaden mot `safetyShutdown`. Behåll provisorisk översättning; exakt felkodstolkning är osäker.

### `component::vicare::entity::sensor::burner_stops_ionization_alignment::name`

- Källa: `Burner stops by ionization alignment`
- Sparad svenska: `Brännarstopp vid joniseringsjustering`
- Källkod: räknaren läses som `getBurnerStopsAll("ionizationAlignment")`; testfixturen har dess AllStops/LastStops-värden.
- Bedömning: Viessmanns servicematerial bekräftar att joniseringselektrodens läge/gap justeras, men kopplar inte den proceduren till ViCare-kategorin. `Joniseringsjustering` är språkligt rimligt men kategoritolkningen är fortfarande osäker.

## Kontroll som utfördes

- Jämförde respektive `strings.json`-källrad med fullständig nyckel och integrationskod.
- Kontrollerade ViCare-testfixturen för exakta API-fältnamn; detta bekräftar att räknarna finns separat, inte deras fysikaliska/felkodsmässiga innebörd.
- Sökning efter exakta API-fältnamn gav ingen indexerad Viessmann-källa. Officiellt Viessmann-material beskriver joniseringselektrod och säkerhetstid i andra sammanhang, men ingen entydig mappning till dessa tre kategorier.
- Ingen svensk text ändrades i denna uppföljning; Lokalise- och TMX-värdena står kvar oförändrade. Följ upp om ViCare API-dokumentation eller en leverantörsförklaring ger exakta definitioner.

Källkod: `homeassistant/components/vicare/strings.json`, `sensor.py`, `tests/components/vicare/test_sensor.py` i ovan angiven revision. Exempel på officiellt referensmaterial om elektroder (inte en mappning av kategorierna): [Viessmann installation and service instructions](https://viessmanndirect.co.uk/files/627e9ed8-30af-4791-9ce9-1d38070423bf/B1HG%20Installation%20and%20service%20instructions.pdf).

## Riktad källkontroll 2026-12-02

En ny sökning på de exakta kategoriorden och API-fälten hittade fortfarande ingen Viessmann-källa som mappar `temperatureMonitorIonizationComparison`, `safetyShutdownErrorShutdown` eller `ionizationAlignment` till en viss fysisk händelse eller felkod. De hittade Viessmann-manualerna beskriver när joniseringselektroden ska justeras och hur joniseringsström kalibreras, men kopplar inte dessa åtgärder till ViCare-räknarna. Se [Viessmanns installations- och servicemanual för Vitodens 200-W](https://viessmanndirect.co.uk/files/3dc2624b-d999-4738-ad13-5623c140553a/Installation%20and%20service%20instructions%206167586VSA00014_1.pdf) och [Viessmanns Vitotronic 300-felsökning](https://www.viessmann.ca/content/dam/public-brands/ca/pdfs/doc/nr2t/vitotronic_300-gw6b_is.pdf/_jcr_content/renditions/original.media_file.inline.file/vitotronic_300-gw6b_is.pdf). De ger teknisk bakgrund men inte den efterfrågade mappningen. Därför ändras inte de tre sparade svenska texterna; uppföljningen står kvar som osäker.

En ytterligare sökning i Viessmanns utvecklarcommunity bekräftar att företagets publika API inte alltid visar samma datapunkter som ViCare-appen; den förklarar inte dessa tre stopporsaker ([Viessmann Community, diskussion om saknade datapunkter](https://community.viessmann.de/t5/The-Viessmann-API/Missing-data-point-heating-burners-0-statistics-burner-hours-and/m-p/181578)). En oberoende HA-integration beskriver API-funktionen som stopp-räknare per orsak och skiljer totalsumma från de senaste stoppen, men listar inte fysisk betydelse för dessa tre kategorier ([ha-vicare-extras README](https://github.com/skornehl/ha-vicare-extras#readme)). Det stärker att källan avser separata räknare, men lämnar deras exakta felkodstolkning olöst.
