# OpenXcom Mods — Final Mod Pack svenskgranskning

**Pågår:** resursen har 1 487 strängar. Blocken 0–99, 100–199, 200–299, 300–399, 400–499 och 500–599 är radgranskade, sparade och API-verifierade. 600 granskade mål lästes tillbaka från Transifex. Den aktuella API-inventeringen visar 419 översatta och 1 068 tomma mål; tre strängar på rad 810–812 har tillkommit utanför de granskade blocken och är ännu inte granskade.

- Resurs: `o:openxcom:p:openxcom-mods:r:final-mod-pack`
- 143 mål var redan översatta när granskningen började; befintliga mål i granskade block jämfördes och rättades där det behövdes.
- Exakta, kontextpassande TM-träffar användes i blocken 0–99, 100–199, 200–299, 300–399 respektive 400–499: 57, 65, 1, 2, 74 respektive 64. Felaktiga kontextträffar som `San Diego` → `Malmö` avvisades.
- Alla 600 mål i granskade block lästes tillbaka från Transifex API. Ingen tom sträng finns i blocken och inga platshållare avviker.
- `msgfmt --check` godkänt för samtliga fyra block. `svlang` hittade inga skrivregelfel eller anglicismer i block 300–399. `l10n-lint` rapporterade 0 fel och 0 varningar; en informationsnotis gäller ortnamnet `Salt Lake City`, som korrekt behålls oförändrat. I block 400–499 hittade `svlang` inga skrivregelfel eller anglicismer och `l10n-lint` 0 fel/0 varningar; den enda informationsnotisen gäller ortnamnet `Dar es Salaam`, som korrekt behålls oförändrat. I block 500–599 gav `svlang` inga skrivregelfel eller anglicismer och `l10n-lint` 0 fel/0 varningar. Hunspell-träffar granskades manuellt; egennamn och specialtermer lades inte automatiskt till i ordlistan.
- Transifex returnerade HTTP 403 `permission_denied` när granskarflaggan skulle sättas. Innehållet är sparat och verifierat men kan inte markeras som granskat med kontots behörighet.

Blockfiler och API-readback säkerhetskopieras till `yeager/translations` på `main`. Fullständig TMX för hela resursen skapas när hela resursen är granskad.
