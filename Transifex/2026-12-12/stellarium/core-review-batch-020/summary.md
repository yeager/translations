# Stellarium core review batch 020

- Reviewed one generic core narration fragment: `is` → `är`.
- Source references: `src/core/modules/Planet.cpp:2201`, `src/core/modules/Nebula.cpp:1755`; both use it between an object name and its type.
- API readback confirmed the reviewed target exactly. No target change was necessary.
- Core resource: 7760/7966 strings reviewed.
- QA: focused PO compiles; Swedish writing rules and svengelska pass; l10n-lint reports no issues.
- Final live API audit: 206 strings remain unreviewed; all 206 match the snapshot and fall within excluded Sky Culture/Sky Culture Maker, Planetary Features, constellation, or skyculture narration scopes. No in-scope strings remain. Audit details are in `remaining-api-audit.json`.
