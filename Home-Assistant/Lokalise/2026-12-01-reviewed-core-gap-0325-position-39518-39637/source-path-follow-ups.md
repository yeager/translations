# Källvägar och uppföljningar – batch 0325

Aktuell Core-revision: `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- 23 legacyvägar i Template-integrationen flyttades från `sections::advanced_options` till `sections::additional_options`. De mappar till aktuell Core-källreferens `component::template::common::availability`, `component::template::common::availability_description` eller `component::template::common::additional_options`; engelska källor och svenska ägare kontrollerades live.
- `component::template::config::step::light::data_description::temperature` ersattes i aktuell Core av `...::temperature_kelvin`. Den nya engelska källan anger uttryckligen kelvin; den svenska måltexten kompletterades med samma enhet.
- 57 referensanvändningar jämfördes med 37 unika ägare; inga kvarstående textskillnader eller olösta källvägar.
