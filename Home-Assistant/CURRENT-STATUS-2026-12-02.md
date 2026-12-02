# Home Assistant Core – aktuell granskningsstatus

Uppdaterad 2026-12-02. Mot aktuell Home Assistant Core `dev` `868dc22499588e431ccde2abd2a56cd4ae1086f8` visar täckningsauditen **68 771/68 771 nycklar med dokumenterat radgranskningsspår; 0 saknas**. Resultat: [täckningsaudit](Lokalise/2026-12-02-review-coverage-latest-dev.json). Samtliga aktiva Core-nycklar har således granskats eller referensverifierats.

## Nya livekontroller

- 18 aktiva Core-nycklar som saknade svensk måltext kompletterades i Lokalise; samtliga sparades, GET-lästes tillbaka och fick `is_unverified=false`. Full nyckelrapport: [42 poster i Lokalise-filterkontrollen](Lokalise/2026-12-02-untranslated-missing-swedish-42/report.md).
- Färsk Lokalise-kontroll 2026-12-02 07:46 UTC: 11 poster har tom svensk text (8 namngivna äldre nycklar och 3 ID:n utan key-detaljer); 16 poster är `Unverified` (13 ID:n utan key-detaljer och tre arkiverade Tesla-nycklar). Ingen motsvarar aktiv Core-källa. Se `Lokalise/2026-12-02-untranslated-missing-swedish-42/current-untranslated-readback-fresh.json` och `current-unverified-readback-fresh.json`; äldre snapshotar behålls som historik.
- 113 tidigare granskade TMX-värden och 5 tidigare rapporterade aktiva rader verifierades retroaktivt i Lokalise. De tre äldre MQTT/Velbus-flaggorna markerades också verifierade.
- Två dokumenterade follow-ups löstes mot leverantörsdokumentation (Imou, INDI Allsky); Growatt-etiketten förtydligades mot aktuell Core-källtext.

## Kvarstående semantiska uppföljningar

Tre ViCare-burner-stop-kategorier behöver exakt felkodsmappning från Viessmann; frågan är rapporterad i [#195993](https://github.com/home-assistant/core/issues/195993): `temperature_monitor_ionization_comparison`, `safety_shutdown_error_shutdown` och `ionization_alignment`. Texterna är sparade med tydligt dokumenterad osäkerhet i rapporten för de 18 kompletteringarna. Hue `unload_failed` och iCloud `last_wiped` verifierades mot aktuell källa och behölls; Huawei LTE är API-avstämd och synkad; Russound RIO:s felaktiga `Ljudstyrka` korrigerades till `Loudness` och lästes tillbaka. Äldre UniFi Protect-källvägar saknas i aktuell Core och ligger utanför aktiv täckning. Två uppströmsluckor återstår i Core-strängkällan trots aktiv kod: Alexa Devices saknar fem binärsensorsträngar och Z-Wave JS saknar `signal_strength`. MQTT-beskrivningen har ett grammatikfel i engelska källan; Miele har `Tart flambè` samt två kodnycklar med `hazlenut`-stavning. Dessa är Core-källuppföljningar, inte saknade svenska Lokalise-översättningar. Se [uppföljningsrapport](Lokalise/2026-12-02-watchlist-follow-up.md).

## Rapporterade källfel

Fem felrapporter och en begäran om ViCare-förtydligande skickades och lästes tillbaka som öppna issues: [Alexa Devices #195986](https://github.com/home-assistant/core/issues/195986), [Z-Wave JS #195987](https://github.com/home-assistant/core/issues/195987), [MQTT #195988](https://github.com/home-assistant/core/issues/195988), [Miele – synligt namn #195989](https://github.com/home-assistant/core/issues/195989), [Miele – program-ID-sensorvärden #195990](https://github.com/home-assistant/core/issues/195990) och [ViCare #195993](https://github.com/home-assistant/core/issues/195993). Kvitto: [`2026-12-02-core-source-issues.json`](Lokalise/2026-12-02-core-source-issues.json).

## TMX och verktyg

Kanonisk HA Core-TMX ligger direkt i roten av `yeager/swedish-tm` och speglas i `yeager/translations/Home-Assistant/`. Validering passerade: **67 595 enheter** (66 416 Lokalise-ID, 1 178 historiska source-key-ID och 1 lokal osparad proposition), SHA-256 `505172c27de4615cad32220739057262d9f43f452bf92908006a1f030e80483a`. Kopiorna är identiska. Retroaktiv kontroll matchade 46 sparade/kompletterade översättningar mot exakt EN/SV-text och Lokalise-ID; två tidigare saknade poster lades till (Powerwall och Scrape). Se [TMX-readback](Lokalise/2026-12-02-reviewed-core-uncovered-0362-next-120/tmx-reconciliation-readback.json). Svlang skrivregler och svengelska kontroller passerade för de retroaktiva tilläggen; Hunspell godkände orden.

`yeager/swedish-tm` har redan publicerat release `v1.1.34` den 2026-12-02; ingen ytterligare release görs samma dag.

Huawei LTE-uppföljningen synkade färsk Lokalise-text i TMX; Russound RIO:s `Ljudstyrka` korrigerades till `Loudness` och API-lästes tillbaka. Hunspell fick de saknade oautentiserade och loudness-formerna; verktygstesterna passerade. Aktuell TMX SHA-256: `505172c27de4615cad32220739057262d9f43f452bf92908006a1f030e80483a`.
