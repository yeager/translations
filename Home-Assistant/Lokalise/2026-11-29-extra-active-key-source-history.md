# HA Core: extra aktiva Lokalise-nycklar – källhistorik, 2026-11-29

Alla **9 360** aktiva nycklar utan exakt aktuell källmotsvarighet har jämförts med aktuell Core-källa, två daterade ögonblicksbilder, 2024+-historik i `strings.json` och därefter 514 tidigare omatchade nycklar mot **499 unika release-taggar till och med 2023** samt **7 910 unika JSON-källblobbar från pre-2024 Git-ändringar**. Matchningarna räknar bara faktiska textvärden, inte överordnade JSON-objekt. Historikträffar visar att en nyckel förekommit; de avgör inte om den ska arkiveras. Inga Lokalise-nycklar har ändrats.

| Klass | Antal | Bedömning |
|---|---:|---|
| Felaktigt terminalt kolon; motsvarar aktuell källnyckel | 198 | Befintlig svensk text; rätta Lokalise-nyckelnamnet. |
| Ägarnyckel för aktuella plural/optionsblad | 2 | Behåll; täcker Denon- och Roborock-formerna. |
| Exakt källträff i 2026-11-26-ögonblicksbild | 5 | Källan saknas 2026-11-28; historikträff. |
| Exakt källträff i 2026-11-18-ögonblicksbild | 112 | Saknas i senare ögonblicksbilder; historikträff. |
| Träff i `strings.json`-historik från 2024 och framåt | 8 529 | Historisk källa verifierad; kontrollera borttagning/ersättning före arkivering. |
| Träff som textblad i release-taggar till och med 2023 | 57 | Exakt textvärde hittat i `strings.json` eller `translations/en.json`. |
| Träff som textblad i pre-2024 Git-commits | 2 | Exakt textvärde hittat mellan release-taggar. |
| Legacy-plattformnyckel mappad till aktuell aktiv Core-källa | 339 | Entydig nyckelomvandling; gammal svensk text är inte jämförd och ska inte överföras automatiskt. |
| Ingen träff i kontrollerade källor eller legacy-mappning | 116 | Inte bevis på att nyckeln aldrig funnits. Kodgenererade tillståndstexter, källflyttar och äldre format kvarstår. |

Leaf-valideringen av samtliga 8 529 nyare Git-historikträffar finns i `2026-11-29-2024plus-history-leaf-validation.json`. Detaljer per nyckel om källhistorik finns i `2026-11-29-extra-key-git-history-hits-2024plus.json`, `2026-11-29-extra-key-release-tag-hits-pre2024.json` och `2026-11-29-extra-key-git-commits-pre2024.json`. De 339 legacy-mappningarna listas i `2026-11-29-extra-key-legacy-platform-to-current-map.md`/`.json`. Alla 9 360 nyckel-ID:n och klassningar finns i `2026-11-29-extra-active-key-source-history.json`.
