# Retroaktiv korrigering – UniFi Protect sabotagehändelser

Datum: 2026-11-28 · Core-revision `1d07105b760c73093145526a51758938e87cc658`

| Fullständig nyckel | Engelska | Tidigare svenska | Sparad svenska | Kommentar |
|---|---|---|---|---|
| `component::unifiprotect::entity::event::alarm_hub::state_attributes::event_type::state::device_tamper` | Hub tampered | Hubben har manipulerats | **Sabotage upptäckt på hubben** | Alarmhubbens enhetshändelse. Den tidigare texten var en falsk vän och lät som om någon hade manipulerat själva hubben; källan betecknar ett tamperlarm. |
| `component::unifiprotect::entity::event::alarm_hub::state_attributes::event_type::state::tamper` | Tampered | Manipulerad | **Sabotage upptäckt** | Tamper-händelse från alarmhubben. |
| `component::unifiprotect::entity::event::alarm_hub_input::state_attributes::event_type::state::tamper` | Tampered | Manipulerad | **Sabotage upptäckt** | Samma källhändelse för alarmhubbens ingång. |

Alla tre värden sparades och API-lästes tillbaka. De förs in i Home Assistant-TM med respektive Lokalise-ID. `Entry opened/closed` behålls tills officiell produktdokumentation klargör om ingången alltid avser en dörrsensor eller en generell alarmzon.
