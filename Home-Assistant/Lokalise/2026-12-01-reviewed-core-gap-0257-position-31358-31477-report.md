# Home Assistant Core – granskning 0257-position-31358-31477

Datum 2026-12-01. Lokalise-råindex 31 358–31 477 (inte kvar-räkning).

## Omfattning och tidigare arbete

- Alla 120 poster jämfördes mot aktuell Core-källa, Lokalise och hela tidigare rapportarkivet. Samtliga 120 hade tidigare radgranskats; aktuell engelsk och svensk text matchar senaste historiska snapshot för samtliga. Inga nya strängar, textändringar eller olösta rapportpunkter hittades i spannet.
- 99 aktiva direkta strängar, 9 referenser och 12 äldre källvägar utan aktuell Core-nod. Samtliga 12 saknade vägar finns i tidigare dokumentation och uteslöts ur verifierad TM.
- Inga ändringar behövde skickas till Lokalise. Alla 108 aktiva mål GET-verifierades; tomma: 0, pluralposter: 0, platshållarmismatchar: 0.
- Alla 9 referenskanter kontrollerades mot 8 ägare; mismatchar: 0.
- Inga måltexter hade ändrats sedan föregående granskning, så svlang/Hunspell kördes inte på nytt i denna batch. Tidigare kontroller för de oförändrade målen behålls i ursprungsrapporterna; verktygsfiler eller ordlistor ändrades inte.
- TMX validerad som XML med unika translation-ID:n: 64256 poster, SHA-256 `4e1d6cc0c284b49d102f58889c9a345ad23208c25d3d732271a4824fadde3937`.

## Äldre nycklar utan aktiv källnod

- `component::homewizard::entity::sensor::uptime::name` — `Uptime` → `Drifttid`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::mastodon::exceptions::integration_not_found::message` — `Integration "{target}" not found in registry.` → `Integration ”{target}” hittades inte i registret.`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::mastodon::exceptions::not_loaded::message` — `{target} is not loaded.` → `{target} är inte inläst.`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::mastodon::issues::deprecated_notify_action::description` — `The Notify action for Mastodon is deprecated.

Use the `mastodon.post` action instead.` → `Aviseringsåtgärden för Mastodon är utfasad. 
 
 Använd åtgärden `mastodon.post` istället.`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::mastodon::issues::deprecated_notify_action::title` — `Deprecated Notify action used for Mastodon` → `Utfasad aviseringsåtgärd som används för Mastodon`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::lamarzocco::entity::sensor::drink_stats_coffee::unit_of_measurement` — `coffees` → `kaffekoppar`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::lamarzocco::entity::sensor::drink_stats_coffee_key::name` — `Coffees made Key {key}` → `”Kaffekoppar bryggda”-nyckel {key}`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::lamarzocco::entity::sensor::drink_stats_coffee_key::unit_of_measurement` — `coffees` → `kaffekoppar`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::lamarzocco::entity::sensor::drink_stats_flushing::unit_of_measurement` — `flushes` → `sköljningar`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::openai_conversation::options::error::model_not_supported` — `This model is not supported, please select a different model` → `Denna modell stöds inte, välj en annan modell`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::openai_conversation::options::step::init::data::reasoning_effort` — `Reasoning effort` → `Resonemang ansträngning`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::openai_conversation::options::step::init::data_description::reasoning_effort` — `How many reasoning tokens the model should generate before creating a response to the prompt (for certain reasoning models)` → `Hur många resonemangstoken modellen ska generera innan ett svar på prompten skapas (för vissa resonemangsmodeller)`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.

## Radspårning

Alla fullständiga nycklar med engelska/svenska livevärden, källstatus, referenser och beslut finns i snapshot, precheck, review-JSON och TMX-manifest bredvid rapporten.
