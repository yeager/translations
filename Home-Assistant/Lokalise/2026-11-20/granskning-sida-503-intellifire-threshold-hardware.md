# Home Assistant Core – svensk granskning, sida 503

Datum: 2026-11-20  
Status: sparat och återläst i Lokalise

Granskade nycklar omfattar IntelliFire, PECO, Samsung TV, Threshold samt återanvända referenser för Home Assistant Sky Connect och Home Assistant Yellow. Referenserna kontrollerades som referenser och lämnades oförändrade. Thresholds `Input sensor` använder samma källa som Utility Meter och den befintliga svenska referensen är därför korrekt.

| Fullständig nyckel | Tidigare svenska | Sparad svenska | Motivering |
| --- | --- | --- | --- |
| `component::samsungtv::config::error::invalid_pin` | `PIN-koden är ogiltig, försök igen.` | `PIN-koden är ogiltig. Försök igen.` | Två självständiga satser ska avgränsas med punkt; versal inleder den nya meningen. |

Källkontroll: Home Assistant Cores aktuella `threshold/strings.json` och `utility_meter/strings.json` på `dev` bekräftar att båda fälten heter `Input sensor` och ska dela svensk formulering.

## Komplettering 2026-11-29 — batch 78

Två menyreferenser skilde sig från sina verifierade titelägare i Lokalise; de synkroniserades med ägarnas text.

| Fullständig nyckel | Tidigare svenska | Aktuell svenska | Motivering |
|---|---|---|---|
| `component::homeassistant_hardware::silabs_multiprotocol_hardware::options::step::addon_menu::menu_options::reconfigure_addon` | `Omkonfigurera stöd för multiprotokoll på IEEE 802.15.4-radio` | `Konfigurera om stöd för multiprotokoll på IEEE 802.15.4-radion` | Matchar titelreferensens etablerade ordföljd och bestämda form `radion`. |
| `component::homeassistant_hardware::silabs_multiprotocol_hardware::options::step::addon_menu::menu_options::uninstall_addon` | `Ta bort stöd för multiprotokoll på IEEE 802.15.4-radio.` | `Ta bort stöd för multiprotokoll på IEEE 802.15.4-radion` | Matchar titelreferensen och tar bort en felaktig avslutande punkt. |
