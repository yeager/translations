# Home Assistant Core – aktuell granskningsstatus

Uppdaterad 2026-12-02. Mot aktuell Home Assistant Core `dev` `868dc22499588e431ccde2abd2a56cd4ae1086f8` visar täckningsauditen **68 771/68 771 nycklar med dokumenterat radgranskningsspår; 0 saknas**. Resultat: [täckningsaudit](Lokalise/2026-12-02-review-coverage-latest-dev.json). Samtliga aktiva Core-nycklar har således granskats eller referensverifierats.

## Nya livekontroller

- 18 aktiva Core-nycklar som saknade svensk måltext kompletterades i Lokalise; samtliga sparades, GET-lästes tillbaka och fick `is_unverified=false`. Full nyckelrapport: [42 poster i Lokalise-filterkontrollen](Lokalise/2026-12-02-untranslated-missing-swedish-42/report.md).
- Färsk Lokalise-kontroll 2026-12-02 07:46 UTC: 11 poster har tom svensk text (8 namngivna äldre nycklar och 3 ID:n utan key-detaljer); 16 poster är `Unverified` (13 ID:n utan key-detaljer och tre arkiverade Tesla-nycklar). Ingen motsvarar aktiv Core-källa. Se `Lokalise/2026-12-02-untranslated-missing-swedish-42/current-untranslated-readback-fresh.json` och `current-unverified-readback-fresh.json`; äldre snapshotar behålls som historik.
- 113 tidigare granskade TMX-värden och 5 tidigare rapporterade aktiva rader verifierades retroaktivt i Lokalise. De tre äldre MQTT/Velbus-flaggorna markerades också verifierade.
- Två dokumenterade follow-ups löstes mot leverantörsdokumentation (Imou, INDI Allsky); Growatt-etiketten förtydligades mot aktuell Core-källtext.

## Kvarstående semantiska uppföljningar

Tre ViCare-burner-stop-kategorier behöver exakt felkodsmappning från Viessmann: `temperature_monitor_ionization_comparison`, `safety_shutdown_error_shutdown` och `ionization_alignment`. Texterna är sparade med tydligt dokumenterad osäkerhet i rapporten för de 18 kompletteringarna. Äldre rapporter har även bevakningsanteckningar för Hue `unload_failed`, iCloud `last_wiped` och Huawei LTE `serial_number_not_found_unauthenticated`; de lämnades enligt tidigare radgranskning och återöppnas om källan eller integrationsbeteendet ändras.

## TMX och verktyg

Kanonisk HA Core-TMX ligger direkt i roten av `yeager/swedish-tm` och speglas i `yeager/translations/Home-Assistant/`. Validering passerade: **67 595 enheter** (66 416 Lokalise-ID, 1 178 historiska source-key-ID och 1 lokal osparad proposition), SHA-256 `62dc7aee0bd7fec5944a0baa10dbf4f3ba7db1066fbdc8038b76f60907d39d3c`. Kopiorna är identiska. Retroaktiv kontroll matchade 46 sparade/kompletterade översättningar mot exakt EN/SV-text och Lokalise-ID; två tidigare saknade poster lades till (Powerwall och Scrape). Se [TMX-readback](Lokalise/2026-12-02-reviewed-core-uncovered-0362-next-120/tmx-reconciliation-readback.json). Retroaktiv kontroll matchade 46 sparade/kompletterade översättningar mot exakt EN/SV-text och Lokalise-ID; två tidigare saknade poster lades till (Powerwall och Scrape). Se [TMX-readback](Lokalise/2026-12-02-reviewed-core-uncovered-0362-next-120/tmx-reconciliation-readback.json). Svlang skrivregler och svengelska kontroller passerade för de retroaktiva tilläggen; Hunspell godkände orden.

`yeager/swedish-tm` har redan publicerat release `v1.1.34` den 2026-12-02; ingen ytterligare release görs samma dag.
