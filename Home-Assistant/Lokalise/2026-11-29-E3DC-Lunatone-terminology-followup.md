# HA Core – uppföljning av E3/DC och Lunatone-termer

Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`. Lokalise-texterna återlästes efter granskning och rättades den 2026-11-29. De tre E3/DC-värdena finns nu sparade i Lokalise och i den kanoniska TMX-filen; tidigare texter och förslag bevaras som spårbar beslutshistorik i `2026-11-29-e3dc-term-review-resolution.tmx`.

| Fullständig nyckel | Befintlig, sparad svenska | Lokal rekommendation | Status och motivering |
|---|---|---|---|
| `component::e3dc::entity::sensor::power_meter_type::state::control_bypass` | Förbikoppling av styrning | **Förbikoppling av regleringen** | Sparad och API-återläst. E3/DC:s typ 10 heter ”Regelungsbypass”; källan förklarar att mätvärdet inte ska ladda eller ladda ur batteriet. ”Reglering” återger funktionen bättre än den vaga ”styrning”. |
| `component::e3dc::entity::sensor::power_meter_type::state::external_farm` | Extern anläggning | **Extern effektmätare för energipark** | Sparad och API-återläst. E3/DC-manualen beskriver ”Farm-Zähler” som en mätare för extern farmproduktion; produktmaterialet beskriver energiparker som samordnade system av produktion, lagring och förbrukning. |
| `component::e3dc::entity::sensor::power_meter_type::state::farm` | Anläggning | **Energipark** | Sparad och API-återläst. E3/DC använder ”energy farm” för ett samordnat system med flera produktions- och lagringsenheter; ”energipark” är en naturlig svensk term för den här typen av anläggning. |
| `component::lunatone::entity::button::scan_start::name` | Skanning: starta systemutbyggnad | – (behåll) | Lunatones officiella manual bekräftar att system extension behåller adresserade enheter och adresserar nya. Befintlig översättning återger funktionen; uppföljningen är avslutad utan textändring. |

Källor och kontroll:

- Home Assistant Core `strings.json` och `sensor.py` på revisionen ovan: E3/DC:s `PowerMeterType` är en enum för effektmätaren; Lunatone-knappen skickar `newInstallation=False` för system extension.
- E3/DC:s installationsmanual (utgiven av E3/DC GmbH) beskriver Farm-Zähler som ”Zähler für externe Farmproduktion”: https://solar-home.ch/wp-content/uploads/2020/05/solarhome_speicher_e3dc_s10epro_installationsanleitung_v4-20_2019-03-22_235f7fd80b0900c5145e6e5d5ea.pdf (s. 196).
- E3/DC:s produktmaterial beskriver energiparker som samordnade PV-system, andra generatorer, lagring och förbrukare: https://www.e3dc.com/en/wp-content/uploads/sites/3/2022/06/E3DC_brochure_product_technology.pdf (s. 25–26). Registertyp 10 ”Regelungsbypass” och dess batteribeteende finns i [E3/DC-registeröversikten](https://github.com/Brovning/e3dc/blob/main/README.md).
- Lunatones officiella Home Assistant-manual för DALI-systemutökning: https://www.lunatone.com/wp-content/uploads/2026/08/Lunatone_Home_Assistant_EN_M0029.pdf
- Swedish FOSS-termträffar för ”bypass” avser främst verbet ”förbigå/kringgå”; ingen direkt träff för ”energipark” eller ”energy farm” hittades. Hunspell-SV-projektordlistan godkänner alla rekommenderade svenska former; `svlang natural` gav 10/10.
