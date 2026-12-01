# Uppföljningar – batch 0299

- Lokalise avvisade uppdatering av `is_reviewed` med HTTP 403 (`No permission to update translation status`). Textändringarna kunde sparas och API-läsas tillbaka; statusflaggan ändrades inte.
- Två Matter PIN-längdskällor saknar direkt motsvarighet i den pinnade Core-källan och exakt alias kunde inte hittas: `component::matter::entity::sensor::max_pin_code_length::name` och `component::matter::entity::sensor::min_pin_code_length::name`. Deras befintliga fältbetydelse är granskad och översättningarna uppdaterade, men källmappningen lämnas uttryckligen öppen.
- Äldre Matter PIR-nyckel och tio MQTT selector-val mappades till exakta aktuella källor/ägare; samtliga svenska värden matchar live-ägaren.
