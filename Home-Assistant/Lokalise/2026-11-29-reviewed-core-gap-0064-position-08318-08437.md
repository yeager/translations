# Home Assistant Core – granskning batch 64

Granskade Lokalise-positioner **8318–8437** (120 rader).

- 46 direkta källmatchningar, 68 live-referenser och sex äldre källvägar utan direkt aktuell motsvarighet. Alla 68 referenser verifierades mot aktiva ägare; tomma mål 0, platshållaravvikelser 0.
- Fyra Nextcloud-nycklar flyttades från `config.step.user` till `config.step.config`; engelska källtexter och mål verifierades mot de nya ägarna. DKeys reauth-text matchar den aktiva gemensamma `common::config_flow::abort::reauth_successful`. BMW Connected Drive är borttagen ur Core. Fem äldre källvägar mappades till levande ägare; BMW-raden saknar aktuell motsvarighet.
- Fyra Lokalise-värden sparades och API-återlästes:

| Fullständig nyckel | Befintlig text | Föreslagen och sparad text | Motivering |
| --- | --- | --- | --- |
| `component::nextcloud::config::step::config::description` | Ange din Nextcloud-information. | Ange dina Nextcloud-uppgifter. | Tydligare svenska för formulärets anslutningsuppgifter. |
| `component::nextcloud::config::step::user::description` | Ange din Nextcloud-information. | Ange dina Nextcloud-uppgifter. | Synkar kvarvarande äldre nyckel med den aktiva ersättaren. |
| `component::counter::entity_component::_::state_attributes::initial::name` | Ursprungligt värde | Startvärde | Konsekvent och tydlig etikett för värdet när räknaren startar. |
| `component::input_number::entity_component::_::state_attributes::initial::name` | Initialt värde | Startvärde | Samma engelska etikett får samma svenska term. |

- `svlang` utan skrivregelfel eller anglicismer. Hunspell-flaggarna för varumärke och term kontrollerades manuellt. Inga källkodsfel hittades i dessa rader.

Nästa Lokalise-position: **8438**.
