# HA Core: fas-, veckodags- och temperaturreferensnamn

Datum: 2026-12-23  
Plattform: Lokalise  
Språk: svenska (`sv`)  
HA Core-källrevision: `4f1bae1ee4663c40ae5ebd847139ee9ea6f0a2e1`  
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Granskning

Granskningen omfattar 11 strängar: ett Intesis Modbus-knappnamn, tre E3DC-fasnamn och sju UniFi-schemanamn för veckodagar. Källkontexten bekräftar att Intesis-knappen rensar den externa temperaturreferensen, att E3DC skickar fasbeteckningen genom `{phase}` och att UniFi-strängarna namnger schemabrytare för respektive veckodag.

Ändringarna rättar en felaktig översättning av *Clear* (`Tydlig` → `Rensa`), gör svenska fasetiketter idiomatiska med `i fas {phase}` och använder svensk gemen efter kolon i veckodagsnamnen. E3DC-termen *apparent power* följer HA-terminologin `skenbar effekt`. Alla aktuella värden kontrollerades genom en ny Lokalise API-läsning efter sparning.

## Kvalitetskontroller

- `l10n-lint`: 11 poster, 0 fel och 0 varningar.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang svengelska`: inga anglicismer hittades.
- `hunspell-sv`: enda flaggan är `phase`, som kommer från den tekniska platshållaren `{phase}` och inte är svensk löptext.
- Terminologikontroll: HA:s granskade terminologilista bekräftar `skenbar effekt` och `utomhustemperatur`; Lokalise TMX innehåller etablerade paralleller för `Spänning i fas 1/2/3`.
- `swedish-tm` och `swedish-foss-terminology` CLI finns inte installerade i denna exekveringsmiljö. Befintliga TMX- och HA-terminologifiler användes som referens; inga resultat från saknade CLI verktyg påstås.

## Filer

- `reviewed.sv.po`: de 11 granskade svenska strängarna med nyckelkontext.
- `verified-changes.json`: före-/eftervärden och post-save live-readback.
- `live-readback.json`: fristående aktuell Lokalise API-readback.
- `qa-summary.json`: maskinläsbart sammanfattade kontroller.
