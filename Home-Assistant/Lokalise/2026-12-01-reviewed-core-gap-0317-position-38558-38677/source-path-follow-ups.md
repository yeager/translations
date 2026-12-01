# Källsökväg att följa upp – batch 0317

Källrevision: `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

## Position 38 650 — `component::tuya::entity::switch::indexed_socket::name`

Nyckeln finns inte i aktuell Tuya `strings.json` eller switch-runtime. Den aktuella koden använder en generell `socket`-översättning utan `{index}`. Källtexten skiljer sig därför från den gamla Lokalise-nyckeln, och det saknas stöd för att mappa bort platshållaren. Behåll som historisk post tills en äldre källrevision eller uttrycklig migrering kan bekräftas.
