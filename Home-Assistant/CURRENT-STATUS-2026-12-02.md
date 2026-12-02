# Home Assistant Core – aktuell granskningsstatus

Uppdaterad 2026-12-02. Mot aktuell Home Assistant Core `dev` `868dc22499588e431ccde2abd2a56cd4ae1086f8` visar täckningsauditen **68 771/68 771 nycklar med dokumenterat radgranskningsspår; 0 saknas**. Resultat: [täckningsaudit](Lokalise/2026-12-02-review-coverage-latest-dev.json). Samtliga aktiva Core-nycklar har således granskats eller referensverifierats.

## Nya livekontroller

- 18 aktiva Core-nycklar som saknade svensk måltext kompletterades i Lokalise; samtliga sparades, GET-lästes tillbaka och fick `is_unverified=false`. Full nyckelrapport: [42 poster i Lokalise-filterkontrollen](Lokalise/2026-12-02-untranslated-missing-swedish-42/report.md).
- 33 översättningsposter returneras fortfarande av Lokalises `filter_untranslated=1`; samtliga är utanför aktuell Core-källa (24 namngivna äldre nycklar och 9 ID:n vars key-uppslag ger 404). 16 poster är `Unverified`; ingen motsvarar en aktiv Core-nyckel (13 key-ID:n saknar key-detaljer, 3 är arkiverade Tesla-nycklar). Se `Lokalise/2026-12-02-untranslated-missing-swedish-42/current-untranslated-readback.json` och `current-unverified-readback.json`.
- 113 tidigare granskade TMX-värden och 5 tidigare rapporterade aktiva rader verifierades retroaktivt i Lokalise. De tre äldre MQTT/Velbus-flaggorna markerades också verifierade.
- Två dokumenterade follow-ups löstes mot leverantörsdokumentation (Imou, INDI Allsky); Growatt-etiketten förtydligades mot aktuell Core-källtext.

## Kvarstående semantiska uppföljningar

Tre ViCare-burner-stop-kategorier behöver exakt felkodsmappning från Viessmann: `temperature_monitor_ionization_comparison`, `safety_shutdown_error_shutdown` och `ionization_alignment`. Texterna är sparade med tydligt dokumenterad osäkerhet i rapporten för de 18 kompletteringarna. Äldre rapporter har även bevakningsanteckningar för Hue `unload_failed`, iCloud `last_wiped` och Huawei LTE `serial_number_not_found_unauthenticated`; de lämnades enligt tidigare radgranskning och återöppnas om källan eller integrationsbeteendet ändras.

## TMX och verktyg

Kanonisk HA Core-TMX ligger direkt i roten av `yeager/swedish-tm` och speglas i `yeager/translations/Home-Assistant/`. Validering passerade: **67 594 enheter** (66 415 Lokalise-ID, 1 178 historiska source-key-ID och 1 lokal osparad proposition), SHA-256 `a8745b3d52042715af260f6139420db11401e48413ddda1fa2000c0674f9d4cb`. Kopiorna är identiska. Svlang skrivregler och svengelska kontroller passerade för de retroaktiva tilläggen; Hunspell godkände orden.

`yeager/swedish-tm` har redan publicerat release `v1.1.34` den 2026-12-02; ingen ytterligare release görs samma dag.
