# Home Assistant — Waze-sträng korrigerad i Lokalise

Datum: 2026-12-23. Källa: HA Core `454105a479c32624746b2b963a4a0a572799637b`.

Nyckel: `component::waze_travel_time::options::step::init::data_description::base_coordinates` (Lokalise key 831755196).

- Före: ”När Waze hittar flera matchande platser för en adress väljer den den som ligger närmast dessa koordinater.”
- Efter: ”När Waze hittar flera platser som matchar en adress väljer den plats som ligger närmast dessa koordinater.”

Källtext och gammal översättning lästes om från Lokalise före skrivning. Den nya svenska texten skrevs till translation 8178311999 och lästes tillbaka exakt. `is_fuzzy=false` och `is_unverified=false` efter readback.

QA: enposters `l10n-lint` 0 fel/0 varningar med HA-TM och FOSS-terminologi; `svlang skrivregler` ren; naturlighet 10/10; Hunspell markerade endast egennamnet Waze. Full katalog efter ändringen: 12 kända newline-normaliseringsfel och 2 690 varningar, två färre än före rättelsen.

Samma granskade rad fanns två gånger i lokal TMX. Båda posterna uppdaterades till den verifierade Lokalise-texten; TMX parse och par verifierades, och linter rapporterar inte längre någon TM-avvikelse för strängen.
