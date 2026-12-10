# OpenXcom Mods — Final Mod Pack svenskgranskning

**Pågår:** resursen har 1 487 strängar. Blocken 0–99 och 100–199 är radgranskade, sparade och API-verifierade. 217 mål är nu översatta, 1 270 återstår.

- Resurs: `o:openxcom:p:openxcom-mods:r:final-mod-pack`
- 143 mål var redan översatta när granskningen började; de granskades också där de förekom i de första 200 strängarna.
- 57 och 65 exakta, kontextpassande TM-träffar användes i blocken 0–99 respektive 100–199.
- Alla 200 mål lästes tillbaka från Transifex API. Ingen tom sträng finns i de granskade blocken och inga platshållare avviker.
- `msgfmt --check` godkänt. `svlang` hittade inga skrivregelfel eller anglicismer. `l10n-lint` har 0 fel och 0 varningar i båda blocken. Hunspell flaggade namn och spelspecifika termer; de läggs inte automatiskt till i ordlistan.
- Transifex returnerade HTTP 403 `permission_denied` när granskarflaggan skulle sättas. Innehållet är sparat och verifierat men kan inte markeras som granskat med kontots behörighet.

Blockfiler och API-readback säkerhetskopieras till `yeager/translations` på `main`. Den fullständiga TMX-filen skapas när hela resursen är granskad.
