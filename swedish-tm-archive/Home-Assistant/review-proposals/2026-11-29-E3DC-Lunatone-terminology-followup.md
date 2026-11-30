# HA Core – uppföljning av E3/DC och Lunatone-termer

Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`. Lokalise-texterna nedan återlästes i API den 2026-11-28. De nya svenska alternativen är lokala förslag och är **inte sparade i Lokalise eller i den kanoniska TMX-filen**. De listas separat i `2026-11-29-e3dc-lunatone-local-proposals.tmx`.

| Fullständig nyckel | Befintlig, sparad svenska | Lokal rekommendation | Status och motivering |
|---|---|---|---|
| `component::e3dc::entity::sensor::power_meter_type::state::control_bypass` | Förbikoppling av styrning | Förbikoppling av regleringen | Förslaget är mer precist för E3/DC:s mätartyp `CONTROL_BYPASS`; äldre registerdokumentation använder tyska ”Regelungsbypass”. Befintlig text är begriplig och lämnas orörd tills svensk produktterm verifierats. Osäker terminologi. |
| `component::e3dc::entity::sensor::power_meter_type::state::external_farm` | Extern anläggning | Extern mätare för energipark | E3/DC:s enum används för en effektmätartyp och produktmaterial nämner energiparker och externa mätare. Förslaget förtydligar den underförstådda mätaren. Exakt enumbetydelse och officiell svensk term är fortfarande osäkra. |
| `component::e3dc::entity::sensor::power_meter_type::state::farm` | Anläggning | Energipark | E3/DC använder ”energy farm” om energianläggningskontext. ”Energipark” är ett kontextförslag, inte verifierad produktterminologi. Osäkert; ändra inte Lokalise ännu. |
| `component::lunatone::entity::button::scan_start::name` | Skanning: starta systemutbyggnad | – (behåll) | Lunatones officiella manual bekräftar att system extension behåller adresserade enheter och adresserar nya. Befintlig översättning återger funktionen; uppföljningen är avslutad utan textändring. |

Källor och kontroll:

- Home Assistant Core `strings.json` och `sensor.py` på revisionen ovan: E3/DC:s `PowerMeterType` är en enum för effektmätaren; Lunatone-knappen skickar `newInstallation=False` för system extension.
- E3/DC:s bibliotek `e3dc-ess-modbus` beskriver mätartyperna: https://pypi.org/project/e3dc-ess-modbus/0.2.0/
- E3/DC:s produktmaterial om effektmätning och energiparker: https://www.e3dc.com/en/wp-content/uploads/sites/3/2022/06/E3DC_brochure_product_technology.pdf
- Lunatones officiella Home Assistant-manual för DALI-systemutökning: https://www.lunatone.com/wp-content/uploads/2026/08/Lunatone_Home_Assistant_EN_M0029.pdf
- Swedish FOSS-termträffar för ”bypass” avser främst verbet ”förbigå/kringgå”; ingen direkt träff för ”energipark” eller ”energy farm” hittades. Hunspell-SV-projektordlistan godkänner alla rekommenderade svenska former; `svlang natural` gav 10/10.
