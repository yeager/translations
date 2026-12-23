# HA Core: fuzzy/unverified-poster som saknar aktiv källnyckel

Datum: 2026-12-23. Lokalise-readback gjordes på de sex aktiva poster som hade både fuzzy och unverified. HA Core source `454105a479c32624746b2b963a4a0a572799637b` kontrollerades med HA:s `generate_upload_data` och genererade källnyckelindex.

## Resultat

Alla sex Lokalise-nycklar saknas i det aktuella genererade HA Core-källindexet:

- `component::homeassistant::options::step` — tom pluralstruktur (`one`/`other` tomma) och markerad untranslated.
- `component::engie_be::entity::sensor::supplier_injection_slot_with_ean::name` — gammal sammansatt EAN-nyckel; den aktuella källan har bara basnyckeln `supplier_injection_slot`.
- Fyra `systemmonitor::options::...::legacy`-poster — de gamla YAML-resursinställningarna finns inte i den aktuella `strings.json`; aktuell kod hanterar vissa importerade resurser internt men exponerar inte dessa gamla UI-strängar.

Samtliga poster lämnades orörda. De finns i Lokalise men saknar aktiv källmotsvarighet; de ska därför inte godkännas eller ändras i den här passeringen. API-readback med segment, källtext och flaggor finns i `live-readback.json`.

Music Assistant-källcommits är oförändrade sedan föregående färska statuskontroll. Den kontrollen hade noll tomma, fuzzy eller unverified aktiva svenska mål i frontend, mobile, server och desktop.
