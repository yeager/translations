# Källvägar och uppföljningar – batch 0323

Aktuell Core-revision: `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- Äldre template-ljusnyckel `component::template::config::step::light::data::temperature` mappades till aktuell `...::temperature_kelvin` (samma engelska etikett “Color temperature”).
- Äldre `...::sections::advanced_options::data::availability` mappades till aktuell `...::sections::additional_options::data::availability`, vars text återanvänder `component::template::common::availability`.
- Äldre `...::sections::advanced_options::name` mappades till aktuell `...::sections::additional_options::name` (“Additional options”). Svenskan synkades till `Ytterligare alternativ`.
- MQTT-rader 39285 och 39286: klimatinställningarnas referenser går felaktigt till fläktinställningarnas källa. Källkodsbuggen är rapporterad i `source-code-findings.md`; måltexterna följer för närvarande de befintliga referensägarna tills Core-referenserna rättas.

Aliasmappningarna är spårbara i Lokalise-nyckelstigarna och i aktuell upstream-källa; inga andra källvägar i denna batch är olösta.
