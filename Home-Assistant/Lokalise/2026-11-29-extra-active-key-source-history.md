# HA Core: extra aktiva Lokalise-nycklar – källhistorik, 2026-11-29

Alla **9 360** aktiva nycklar utan exakt aktuell källmotsvarighet har jämförts med aktuell Core-källa, två daterade ögonblicksbilder, 2024+-historik i `strings.json` och – för de 514 återstående nycklarna – **499 unika Home Assistant-release-taggar till och med 2023**. Den äldre taggsökningen omfattade både `strings.json` och `translations/en.json`. Historikträffar visar att en nyckel har förekommit; de avgör inte om den ska arkiveras. Inga Lokalise-nycklar har ändrats.

| Klass | Antal | Bedömning |
|---|---:|---|
| Felaktigt terminalt kolon; motsvarar aktuell källnyckel | 198 | Befintlig svensk text; rätta Lokalise-nyckelnamnet. |
| Ägarnyckel för aktuella plural/optionsblad | 2 | Behåll; täcker Denon- och Roborock-formerna. |
| Exakt källträff i 2026-11-26-ögonblicksbild | 5 | Källan saknas 2026-11-28; historikträff. |
| Exakt källträff i 2026-11-18-ögonblicksbild | 112 | Saknas i senare ögonblicksbilder; historikträff. |
| Träff i `strings.json`-historik från 2024 och framåt | 8 529 | Historisk källa verifierad; kontrollera borttagning/ersättning före arkivering. |
| Träff i release-taggar till och med 2023 | 72 | Exakt nyckel hittad i `strings.json` eller `translations/en.json`; kontrollera ändringshistorik före arkivering. |
| Ingen träff i kontrollerade källor | 442 | Inte bevis på att nyckeln aldrig funnits. Kvarstår kontroll av icke-release-commits, kodgenererade tillståndstexter, flyttade sökvägar och äldre format. |

Detaljer per nyckel, källfil, blob och commit finns i `2026-11-29-extra-key-git-history-hits-2024plus.json` och `2026-11-29-extra-key-release-tag-hits-pre2024.json`. Alla 9 360 nyckel-ID:n och klassningar finns i `2026-11-29-extra-active-key-source-history.json`.
