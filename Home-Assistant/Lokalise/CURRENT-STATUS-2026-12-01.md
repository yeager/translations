# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-01 efter batch 0294. Granskningen fortsätter; Core är inte färdiggranskat.

- Senaste batch: **0294**, indexpositioner 35 798–35 917 (120/120 granskade).
- Källutfall: 45 direkta matchningar, 38 referenser och 37 äldre sökvägar mappade till aktuella Core-fält med identisk engelsk text.
- Lokalise: 13 korrigeringar i intervallet plus en retroaktiv ändring av delad ägare; allt sparat och API-läst tillbaka. Alla 38 referenser matchar.
- QA: 0 tomma mål, 0 pluralnycklar, 0 platshållaravvikelser; alla mål verifierade.
- TMX: 64 409 TU, 14 berörda poster, SHA-256 `d8e3d8f5bbf1d9fa724aedab5be91b2a67399575c2054ec6986aef9de8faeaff`; HA/MA TMX-filer ligger direkt i roten av `swedish-tm`.
- TMX-validatorn uppdaterades för att godta en redan förekommande historisk granskningsstatus; valideringen passerar. Ingen release gjordes.
- Lokalise-index: 77 969 nycklar totalt, 77 949 aktiva; 42 nya nycklar ligger sist i sekvensen och återstår.
- Nästa position: **35 918**. Indexpositioner är inte kvarvarande antal.

Senaste rapport: [`2026-12-01-reviewed-core-gap-0294-position-35798-35917/report.md`](2026-12-01-reviewed-core-gap-0294-position-35798-35917/report.md).
