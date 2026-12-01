# Uppföljningar – batch 0300

Fem äldre Amazon Devices-poster kan inte säkert mappas till aktuell Home Assistant Core-källa. De finns sparade i TMX med status source-path-follow-up; befintlig text bevaras.

- `component::amazon_devices::common::data_country` — Landskodskällan saknar aktuell motsvarighet i alexa_devices; ingen säker exakt ägare hittades. EN `Country code`; SV `Landskod`.

- `component::amazon_devices::common::data_description_country` — Landbeskrivningen finns inte längre i aktuell alexa_devices-källtext och saknar exakt referensägare. EN `The country of your Amazon account.`; SV `Landet för ditt Amazon-konto.`.

- `component::amazon_devices::config::step::user::data::country` — User country-fältet finns inte i aktuell alexa_devices-källtext och saknar exakt referensägare. EN `Country code`; SV `Landskod`.

- `component::amazon_devices::config::step::user::data_description::country` — User country-beskrivningen finns inte i aktuell alexa_devices-källtext och saknar exakt referensägare. EN `The country of your Amazon account.`; SV `Landet för ditt Amazon-konto.`.

- `component::amazon_devices::entity::binary_sensor::bluetooth::name` — Bluetooth-entiteten finns inte i aktuell alexa_devices-källtext; samma engelska ord räcker inte för att fastställa rätt funktion eller ägare. EN `Bluetooth`; SV `Bluetooth`.

Källtexten för component::mqtt::config_subentries::device::error::fan_preset_mode_reset_in_preset_modes_list innehåller grammatikfelet “is not a valid as a preset mode”. Förslag till separat källfix: “Payload \"reset preset mode\" is not a valid preset mode.”
