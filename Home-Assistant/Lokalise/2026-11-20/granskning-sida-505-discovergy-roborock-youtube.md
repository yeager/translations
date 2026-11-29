# Home Assistant Core – svensk granskning, sida 505

Datum: 2026-11-20  
Status: sparat och återläst i Lokalise

Granskade nycklar omfattar Discovergy, Renson, Roborock, YouTube, Climate och Apple TV. Referenser och välformulerade befintliga texter lämnades oförändrade.

| Fullständig nyckel | Tidigare svenska | Sparad svenska | Motivering |
| --- | --- | --- | --- |
| `component::discovergy::entity::sensor::phase_2_power::name` | `Fas 2 Ström` | `Ström fas 2` | Svensk ordföljd och gemen sakbeteckning. |
| `component::discovergy::entity::sensor::phase_2_voltage::name` | `Fas 2 Spänning` | `Spänning fas 2` | Svensk ordföljd och gemen sakbeteckning. |
| `component::discovergy::entity::sensor::phase_3_power::name` | `Fas 3 Ström` | `Ström fas 3` | Svensk ordföljd och gemen sakbeteckning. |
| `component::discovergy::entity::sensor::phase_3_voltage::name` | `Fas 3 Spänning` | `Spänning fas 3` | Svensk ordföljd och gemen sakbeteckning. |
| `component::discovergy::entity::sensor::total_power::name` | `Total ström` | `Total effekt` | `Power` är effekt, inte elektrisk ström. |
| `component::roborock::entity::sensor::cleaning_area::name` | `Städad area` | `Städad yta` | Naturlig svensk term för rengjord golvyta. |
| `component::roborock::entity::sensor::total_cleaning_area::name` | `Totalt städad area` | `Total städad yta` | Naturlig svensk term för ackumulerad rengjord golvyta. |

## Komplettering 2026-11-29 — batch 78

YouTubes återautentiseringstext putsades språkligt.

| Fullständig nyckel | Tidigare svenska | Aktuell svenska | Motivering |
|---|---|---|---|
| `component::youtube::config::step::reauth_confirm::description` | `YouTube-integrationen behöver återautentisiera ditt konto` | `YouTube-integrationen behöver autentisera ditt konto på nytt` | `Autentisera på nytt` är idiomatiskt och tydligare än den direkta kalken `återautentisera`. |
