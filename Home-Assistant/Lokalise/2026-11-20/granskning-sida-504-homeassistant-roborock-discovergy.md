# Home Assistant Core – svensk granskning, sida 504

Datum: 2026-11-20  
Status: sparat och återläst i Lokalise

Granskade nycklar omfattar Home Assistant-åtgärder, Roborock, myStrom och Discovergy. Återanvända referenser lämnades oförändrade.

| Fullständig nyckel | Tidigare svenska | Sparad svenska | Motivering |
| --- | --- | --- | --- |
| `component::discovergy::entity::sensor::phase_1_power::name` | `Fas 1 Ström` | `Ström fas 1` | Svensk ordföljd och gemen sakbeteckning. |
| `component::discovergy::entity::sensor::phase_1_voltage::name` | `Fas 1 Spänning` | `Spänning fas 1` | Svensk ordföljd och gemen sakbeteckning. |

## Komplettering 2026-11-29 — batch 78

Ytterligare kontroll mot aktuell Core-källa hittade en sammanfogad sats i plattformsvarningen och två gamla källvägar utan aktivt integrationsblad.

| Fullständig nyckel | Tidigare svenska | Aktuell svenska | Motivering |
|---|---|---|---|
| `component::homeassistant::issues::platform_only::description` | `Integrationen {domain} stöder inte konfiguration under sin egen nyckel, den måste konfigureras under de plattformar som stöds.

För att lösa detta:

1. Ta bort `{domain}:` från din YAML-konfigurationsfil.

2. Starta om Home Assistant.` | `Integrationen {domain} stöder inte konfiguration under sin egen nyckel. Den måste konfigureras via någon av plattformarna som stöds.

Så här löser du problemet:

1. Ta bort `{domain}:` från YAML-konfigurationsfilen.

2. Starta om Home Assistant.` | Delar den sammanfogade satsen i två meningar, bevarar båda `{domain}`-platshållarna, YAML-raden och båda åtgärdsstegen. |
| `component::discovergy::config::abort::reauth_successful` | `Återautentisering lyckades` | `Återautentisering lyckades` | Integrationen saknar motsvarande aktiv nyckel. Gemensam Core-källa `common::config_flow::abort::reauth_successful` har samma engelska och svenska text; posten behålls som uppföljning, utan påstående om aktivt integrationsblad. |
| `component::airq::entity::sensor::absolute_humidity::name` | `Absolut luftfuktighet` | `Absolut luftfuktighet` | Nyckeln finns inte i aktuell AirQ `strings.json` och saknas i den aktiva sensornyckellistan; behålls som uppföljning. |
