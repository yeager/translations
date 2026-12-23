# HA Core Teslemetry: Valet Mode-status

Datum: 2026-12-23. Rättningen är sparad direkt i Lokalise och verifierad med API-readback.

## Ändring

`component::teslemetry::entity::sensor::guest_mode_mobile_access_state::state::aborted_valet_mode` ändrades från “Avbröts eftersom serviceläget (Valet Mode) var aktiverat” till “Avbröts eftersom parkeringsserviceläget var aktiverat”.

HA-koden mappar enumvärdet `AbortedValetMode` till denna status i `guest_mode_mobile_access_state`. Samma Teslemetry-översättning använder “parkeringsserviceläge” för Valet Mode i tjänsten `set_valet_mode`. Den nya formen följer integrationens svenska term och tar bort den längre, mindre precisa förklaringen.

## Verifiering

- Källrevision: `454105a479c32624746b2b963a4a0a572799637b`.
- API-preflight verifierade key ID, translation ID, engelska källan och exakt tidigare mål. Readback matchar nya målet; fuzzy och unverified är false.
- `l10n-lint`: en post, 0 fel/0 varningar.
- `svlang skrivregler` och consistency: rena. `svlang natural`: 10/10.
- Hunspell-sv: inga okända ord i den nya formuleringen.
- Kanonisk HA-TMX har det tidigare målet, men termkontroll mot en annan aktiv nyckel i samma integration visade “parkeringsserviceläge” som lokaliserad term för Valet Mode.
