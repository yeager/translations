# Verifierad Home Assistant Android-korrigering

Datum: 2026-12-23  
Källa: `home-assistant/android` `main` vid `f90307c61e8ec6316155ca01911018d12d203817`  
Lokalise-projekt: `145814835dd655bc5ab0d0.36753359`

## Ändring

Nyckeln `shortcuts_tile_description` hade svenska `Välj upp till 7 entiteter`, medan aktuell Android-källkod anger `Select up to 14 entities`. Home Assistant använder termen `entitet`; MA/HA-termkontrollen stöder samma term.

Uppdaterad text i Lokalise: **Välj upp till 14 entiteter**.

TM-arkivet från 2026-11-21 bekräftar att den äldre källtexten var `Select up to 7 entities` med svensk text `Välj upp till 7 entiteter`. Lokalise-källan har alltså ändrats utan att måltexten följde med.

## Verifiering

- Kontrollerade Lokalise key ID `130602390`, translation ID `969878888`, engelsk källtext och tidigare svensk text före skrivning.
- Uppdaterade översättningstexten och läste tillbaka den via API; readback matchade exakt.
- l10n-lint på Android-katalogen: 1 702 poster, 55 varningar och 4 fel. Samtliga fyra fel gäller tomma, andra strängar för väckningsord som lämnades orörda. Den korrigerade posten gav inget eget fel.
- svlang: inga skrivregelfel, 10/10 naturlighet, inga anglicismer.
- Hunspell-SV: inga flaggade ord i den korrigerade texten.
- FOSS-termkontroll: `Select` → `Välj`; `Entity` → `Entitet` (ordlistans konsensus för ordet är svag, så HA:s projekterminologi och TM användes som stöd).

Lokalise-API-token saknar behörighet att ändra statusflaggor (403: `No permission to update translation status`). Därför står `is_unverified=true` och `is_reviewed=false` kvar, trots att texten och readbacken verifierades. Den avvisade statusbegäran ändrade inte texten.


## Ytterligare korrigering: aviseringssensor

Källtexten `sensor_description_active_notification_count` säger `It's disabled by default`, medan svenska tidigare sade `Den är aktiverad som standard`. Android-källan placerar texten på beskrivningen av sensorn för aktiva aviseringar. Den tillhörande attributinställningen gäller om aviseringarnas innehåll inkluderas; den är avstängd som standard.

Ny text i Lokalise: **Totalt antal aktiva aviseringar som är synliga för användaren, inklusive tysta aviseringar, ihållande aviseringar och aviseringar om sensoruppdateringar. Attributen innehåller innehållet i alla aviseringar om motsvarande inställning är aktiverad. Inställningen är inaktiverad som standard.**

Förkontrollerade key ID `70397888`, translation ID `505057305`, källtext och tidigare måltext. Lokalise API-readback matchade den nya texten exakt. l10n-lint hade inga fel på posten; Hunspell-SV flaggade inga ord; svlang gav inga skrivregelfel, inga anglicismer och naturlighet 10/10. Översättningen står kvar som `is_unverified=true`, `is_reviewed=false` eftersom API-tokenen saknar rätt att ändra granskningsstatus.

## Ytterligare korrigering: Home Assistant Link

Nyckeln `input_cloud` hade källtexten `Use Home Assistant Link`, men måltexten var `Använd Home Assistant Cloud`. Home Assistant bytte namn från Home Assistant Cloud till Home Assistant Link i 2026.10. Android-koden använder strängen för valet av moln-URL, och aktuell Home Assistant Frontend har redan samma källtext med svensk översättning `Använd Home Assistant Link`.

Uppdaterad text i Lokalise: **Använd Home Assistant Link**.

Förkontrollerade key ID `229258246`, translation ID `1839049233`, källtext och tidigare måltext. Lokalise API-readback matchade exakt. Skrivregler och svlang naturalness/anglicismkontroll gav inga problem; Hunspell-SV flaggade inga ord. `Link` bevaras som del av produktnamnet. Även denna post står kvar som `is_unverified=true`, `is_reviewed=false` eftersom API-tokenen saknar granskarbehörighet. [Officiell namnändring](https://www.home-assistant.io/blog/2026/10/07/release-202610/).


## Verifierad Home Assistant Frontend-korrigering: Bluetooth-adaptrar

Källa: `home-assistant/frontend` `dev` vid `350fd0314c6be60e107b2ae619637e6184add4fd`. Nyckeln `ui::panel::config::dashboard::bluetooth::secondary` har källtexten `Local adapters or network proxies for BLE devices`; den svenska texten var `Lokal anslutning av enheter`.

Uppdaterad text i Lokalise: **Lokala Bluetooth-adaptrar eller nätverksproxyer för BLE-enheter**.

Kontrollerade key ID `779983884`, translation ID `7401052122`, källtext och tidigare måltext. Lokalise API-readback med både `disable_references=1` och upplösta referenser matchade exakt. l10n-lint på posten: 0 fel och 0 varningar. svlang: inga skrivregelfel, 10/10 naturlighet och inga anglicismer. Hunspell-SV flaggade `nätverksproxyer` och `BLE-enheter`; dessa är avsiktliga facktermer/akronymsammansättningar: FOSS-termordlistan anger `Network Proxy` → `Nätverksproxy`, och HA:s TM använder `Bluetooth-adapter`/ `Bluetooth-proxy`. Statusflaggorna ligger kvar som `is_unverified=true`, `is_reviewed=false` eftersom API-tokenen saknar granskarbehörighet.

## Referensgranskning

HA Frontend-nyckeln `ui::panel::lovelace::cards::energy::energy_devices_detail_graph::total_consumed` har källreferensen `energy_resource_graph::total_consumed`, men Lokalises råa svenska målreferens är `energy_gas_graph::total_consumed`. Referenskontrollen markerar därför `whole reference differs`. Den förväntade `energy_resource_graph::total_consumed`-nyckeln saknar svensk måltext; ingen ändring gjordes enligt instruktionen att hoppa över saknade mål. Detta referensfynd är separat från Bluetooth-korrigeringen.
