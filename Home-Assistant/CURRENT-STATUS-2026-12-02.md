# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-02. Core-granskningen pågår; den är inte färdig. Senaste upstream `dev`: `00db2678f915838201aa13d5d2df879b032e4dbb`.

## Senaste batcher

- **0358:** 120/120 rader granskade (54 direkta och 66 alias/42 ägare); inga ändringar i batchen. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0358-next-120/report.md). Batch 0356 fick retroaktivt tio korrigeringar sparade och återlästa: [tilläggsrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0356-next-120/retroactive-corrections-2026-12-02.md).
- **0355:** 120/120 granskade (70 direkta, 50 alias/39 ägare). Fem batchrättelser och en delad ägarrättelse sparades/lästes tillbaka; bland annat Home Assistant-appspråk, varningar till allmänheten och OpenThread Border Router. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0355-next-120/report.md).
- **0354:** 120/120 granskade; fyra rättelser för Home Connect och integrationskategorier. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0354-next-120/report.md).
- **0353:** 120/120 granskade; 18 rättelser, inklusive app-termer och HASE-fasetikett. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0353-next-120/report.md).
- **0352:** 120/120 granskade; fyra Growatt-rättelser, med en IPM-semantikuppföljning kvar. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0352-next-120/report.md).
- **0347–0351:** 600/600 granskade; rapporter per batch.

Lokalise nekar ändring av `is_reviewed`/verifieringsstatus med aktuell token (403); textändringar fungerar och har lästs tillbaka. Ingen Hunspell-paketrelease har gjorts i dag.

## Täckning och nästa steg

Strikt täckningskontroll mot Core `00db2678f915838201aa13d5d2df879b032e4dbb` visar **64 355 av 68 753** nycklar med dokumenterat radgranskningsspår och **4 398 utan spår**. Detta mäter granskning, inte tomma mål. Batch 0359 är nästa: första nyckeln är `component::input_text::entity_component::_::state_attributes::mode::state::text`. Aktuell kandidatlistefil och täckning är uppdaterade; kontrollera aktuell källtext, live-Lokalise och referenser före varje beslut. Granskningen är inte klar.

## Kvarstående uppföljningar

- Batch 0352: kontrollera Growatt `inverter_ipm_temperature` mot exakt växelriktarmodell/API; se radrapporten.
- Tidigare rapporterade saknade källvägar och key-management-uppföljningar kvarstår enligt äldre rapporter. Lokalises statusflaggor kräver Reviewer/review permission; API svarar 403.
