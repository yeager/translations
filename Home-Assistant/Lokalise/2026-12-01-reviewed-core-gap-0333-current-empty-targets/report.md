# Home Assistant Core – aktuella tomma mål och helinventering

- Granskade: 7 aktuella tomma svenska mål; samtliga källor kontrollerade mot HA Core `8c163ad0e1c52436cdd7f31bee4b27dbc54c786b` och referenser upplösta.
- Lokalise API inventering: {A["lokalise_key_count"]} nycklar; källinventering {A["source_key_count"]} strängar. Efter denna batch återstår **0 tomma svenska mål** i aktuell Core-källmängd.
- {len(A["missing_source_keys"])} aktuella Core-strängar saknas fortfarande som Lokalise-nycklar och kan därför inte sparas eller verifieras i Lokalise. Ett ofarligt behörighetskontrollanrop med tom nyckellista svarade `403 Forbidden` och skapade inget. Lokalises API kräver `Manage keys`-administratörsrättighet för att skapa nycklar; spärren kvarstår som blockerande uppföljning ([officiell dokumentation](https://developers.lokalise.com/reference/create-keys)). Fullständig nyckellista finns i `current-full-core-inventory.json`.
- 3 engelska källor har format-/referensdrift i radbrytningar jämfört med Lokalise; identiska sakfel/felöversättningar ska undersökas separat.
- Alla 7 mål nedan skrevs via API, återlästes och markerades `is_unverified=false`. Skrivregler passerade; Hunspell flaggade endast produktnamnet AnyList.

## Granskade poster

### `component::any_list::config::step::reauth_confirm::data::email`
- Källtext: Email
- Befintlig svenska: (tom)
- Förslag och API-återläsning: E-post
- Motivering: Samma etikett som den etablerade gemensamma översättningen common::config_flow::data::email.
- QA: källtext verifierad; inga platshållare; ej plural; `is_unverified=false`.

### `component::any_list::config::step::reauth_confirm::data_description::email`
- Källtext: The email address associated with your AnyList account.
- Befintlig svenska: (tom)
- Förslag och API-återläsning: E-postadressen som är kopplad till ditt AnyList-konto.
- Motivering: Naturlig instruktion; AnyList är produktnamnet.
- QA: källtext verifierad; inga platshållare; ej plural; `is_unverified=false`.

### `component::victron_gx::common::ac_input_2`
- Källtext: AC input 1
- Befintlig svenska: (tom)
- Förslag och API-återläsning: AC-ingång 1
- Motivering: Svensk teknisk term; AC används i Victrons svenska dokumentation.
- QA: källtext verifierad; inga platshållare; ej plural; `is_unverified=false`.

### `component::victron_gx::common::ac_input_3`
- Källtext: AC input 2
- Befintlig svenska: (tom)
- Förslag och API-återläsning: AC-ingång 2
- Motivering: Svensk teknisk term; AC används i Victrons svenska dokumentation.
- QA: källtext verifierad; inga platshållare; ej plural; `is_unverified=false`.

### `component::victron_gx::entity::sensor::vebus_inverter_active_input::state::ac_input_1`
- Källtext: AC input 1
- Befintlig svenska: (tom)
- Förslag och API-återläsning: AC-ingång 1
- Motivering: Referensrad; exakt samma text som den gemensamma källägaren AC-ingång 1.
- QA: källtext verifierad; inga platshållare; ej plural; `is_unverified=false`.

### `component::victron_gx::entity::sensor::vebus_inverter_active_input::state::ac_input_2`
- Källtext: AC input 2
- Befintlig svenska: (tom)
- Förslag och API-återläsning: AC-ingång 2
- Motivering: Referensrad; exakt samma text som den gemensamma källägaren AC-ingång 2.
- QA: källtext verifierad; inga platshållare; ej plural; `is_unverified=false`.

### `component::victron_gx::entity::sensor::vebus_inverter_active_input::state::disconnected`
- Källtext: Disconnected
- Befintlig svenska: (tom)
- Förslag och API-återläsning: Frånkopplad
- Motivering: Kopieras från den gemensamma referensägaren common::state::disconnected.
- QA: källtext verifierad; inga platshållare; ej plural; `is_unverified=false`.

## Öppna omfattningsfrågor

- 203 nycklar i aktuell Core-källa saknar motsvarande Lokalise-nyckel. API-importen har tidigare nekats. De behandlas inte som granskade eller färdiga.
- Käll-/måltextdrift: 3 nycklar; råa referenssträngar och escapeade radbrytningar behöver skiljas från verklig innehållsdrift.
