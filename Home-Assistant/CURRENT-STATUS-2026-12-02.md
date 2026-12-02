# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-02. Core-granskningen pågår och är inte färdig. Senaste upstream `dev`: `00db2678f915838201aa13d5d2df879b032e4dbb`.

## Senaste batcher

- **0354:** 120/120 rader granskade (117 direkta och tre alias/tre ägare). Fyra rättelser sparades och lästes tillbaka: två Home Connect-programnamn synkades med tidsenheterna i ägartexterna, Submit blev ”Skicka in”, och air conditioners blev ”luftkonditioneringsaggregat”. `svlang` utan fynd; Hunspell-träffar avsåg placeholders, samordnade sammansättningar och `sous vide`. TMX validerar med 66 786 enheter, SHA-256 `29f0c1f39417a2cd44a5b0a8f9c9bfbf5709cb648eeb72c10218552c1f8d60be`. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0354-next-120/report.md).

- **0353:** 120/120 rader granskade (85 direkta och 35 alias/21 ägare). 18 rättelser sparades och lästes tillbaka. Äldre Hass.io-åtgärder och åtta referensalias synkades med aktuell app-terminologi; HASE-fasen ”Burning out” rättades till ”Elden falnar”, och Helty-volymsensorn förtydligades. `svlang` utan fynd; Hunspell flaggade endast placeholder-fragment. Ordböckerna fick `Habiticas` och `Helty`-former; testsviten 22/22. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0353-next-120/report.md).
- **0352:** 120/120 rader granskade (104 direkta, 16 alias/14 ägare). Fyra Growatt-etiketter för batteriladdning/urladdning rättades och lästes tillbaka. Ett IPM-namn har dokumenterad kontextfråga; uppföljning krävs innan eventuell ändring. `svlang` utan fynd. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0352-next-120/report.md).
- **0351:** 120/120 granskade; `text till tal` rättades till `text-till-tal`. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0351-next-120/report.md).
- **0350:** 120/120 granskade; FireServiceRota ”Incidenthantering” rättades till ”Svar på larm”. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0350-next-120/report.md).
- **0347–0349:** 360/360 granskade; AnyList och EnergyID/EcoNet rättelser dokumenterade i respektive rapport.

Lokalise nekar ändring av `is_reviewed`/verifieringsstatus med aktuell token (403); textändringar fungerar och har lästs tillbaka. Ingen Hunspell-paketrelease har gjorts i dag.

## Täckning och nästa steg

Strikt täckningskontroll mot Core `00db2678f915838201aa13d5d2df879b032e4dbb`: **63 875 av 68 753** nycklar har dokumenterat radgranskningsspår och **4 878 saknar spår**. Detta mäter granskning, inte tomma Lokalise-mål. Batch 0355 är hämtad live; dess första nyckel är `component::homeassistant::integration_category::security_safety::subcategory::locks_access::name`. Varje post verifieras mot aktuell källtext, live-Lokalise och referenser. Core-granskningen är inte klar.

## Kvarstående uppföljningar

- Batch 0352: kontrollera Growatt `inverter_ipm_temperature` mot exakt växelriktarmodell/API. Källtexten expanderar IPM som “Intelligent Power Management”, men API-fältet heter `ipmTemperature` och produktmaterial använder även IPM för “Intelligent Power Module”. Befintlig svenska behålls tills semantiken är styrkt.
- Tidigare rapporterade saknade källvägar och key-management-uppföljningar kvarstår enligt äldre rapporter. Lokalises statusflaggor kräver Reviewer/review permission; API svarar 403.
