# OpenXcom Mods — Final Mod Pack svenskgranskning

**Pågår:** resursen har 1 487 strängar. Blocken 0–99, 100–199, 200–299 och 300–399 är radgranskade, sparade och API-verifierade. 400 granskade mål lästes tillbaka från Transifex. Den aktuella API-inventeringen visar 419 översatta och 1 068 tomma mål; tre strängar på rad 810–812 har tillkommit utanför de granskade blocken och är ännu inte granskade.

- Resurs: `o:openxcom:p:openxcom-mods:r:final-mod-pack`
- 143 mål var redan översatta när granskningen började; befintliga mål i granskade block jämfördes och rättades där det behövdes.
- Exakta, kontextpassande TM-träffar användes i blocken 0–99, 100–199, 200–299 respektive 300–399: 57, 65, 1 respektive 2. Felaktiga kontextträffar som `San Diego` → `Malmö` avvisades.
- Alla 400 mål i granskade block lästes tillbaka från Transifex API. Ingen tom sträng finns i blocken och inga platshållare avviker.
- `msgfmt --check` godkänt för samtliga fyra block. `svlang` hittade inga skrivregelfel eller anglicismer i block 300–399. `l10n-lint` rapporterade 0 fel och 0 varningar; en informationsnotis gäller ortnamnet `Salt Lake City`, som korrekt behålls oförändrat. Hunspell-träffar granskades manuellt; egennamn och etablerade specialtermer lades inte automatiskt till i ordlistan.
- Transifex returnerade HTTP 403 `permission_denied` när granskarflaggan skulle sättas. Innehållet är sparat och verifierat men kan inte markeras som granskat med kontots behörighet.

Blockfiler och API-readback säkerhetskopieras till `yeager/translations` på `main`. Fullständig TMX för hela resursen skapas när hela resursen är granskad.
