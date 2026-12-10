# OpenXcom Mods — Final Mod Pack svenskgranskning

**Pågår:** resursen innehåller 1 487 strängar. Raderna 0–899 har granskats rad för rad, sparats i Transifex och lästs tillbaka från API:t. Vid senaste inventeringen hade 910 strängar svensk text och 577 tomma mål. En ny översättning upptäcktes på rad 1033 utanför granskade intervall; den återstår att granska.

- Resurs: `o:openxcom:p:openxcom-mods:r:final-mod-pack`
- 143 mål var redan ifyllda när arbetet inleddes. Befintliga översättningar i granskade intervall har kontrollerats och rättats vid behov.
- Alla 900 mål på raderna 0–899 lästes tillbaka från Transifex och matchar granskade mål. Inga tomma mål eller platshållaravvikelser finns i dessa intervall.
- Blocken 700–799 och 800–899 har egna PO-, TMX-, API-readback- och QA-filer. TM-jämförelsen gav 0 kontextmatchningar i 700–799 och 1 i 800–899; den senare är `Machete` → `Machete`.
- `msgfmt --check` passerade för varje block. `svlang` hittade inga skrivregelfel eller kvarvarande anglicismer i 700–899. `l10n-lint` rapporterade 0 fel och 0 varningar i 700–899. Hunspell-träffar granskades manuellt; speltermer och egennamn lades inte automatiskt till i ordlistan.
- Transifex-kontot saknar behörighet att sätta granskarflaggan: API:t returnerade HTTP 403 `permission_denied`. Översättningarna är sparade och API-verifierade men flaggorna är inte satta.

Blockfiler och API-readback säkerhetskopieras till `yeager/translations` på `main`. Den nyupptäckta raden 1033 samt senare intervall ska granskas innan resursens slutliga TMX sammanställs.
