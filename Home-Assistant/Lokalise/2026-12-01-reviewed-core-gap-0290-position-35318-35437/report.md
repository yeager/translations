# Home Assistant Core – batch 0290

- **Positioner:** 35 318–35 437 (120/120). Nästa position: **35 438**.
- **Källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`; Lokalise-index: 77 927 nycklar.
- **Källstatus:** 91 direkta aktuella källmatchningar, 21 delade referenser kontrollerade mot ägarnycklar och 8 historiska Stiebel Eltron-nycklar utan aktiv exakt nod i denna källrevision. Alla 120 hade tidigare rapportspår; historiska värden kontrollerades.
- **Lokalise:** 1 översättning korrigerad och API-läst tillbaka: `component::miele::entity::sensor::program_phase::state::starch_stop`, “Stärkelsestopp” → **“Stärkningsstopp”**. Mieles svenska manualer belägger termen för tvättsteget ([manual 1](https://media.miele.com/downloads/0b/fa/00_F6154D09FD151EECAC976D04340B0BFA.pdf#page=16), [manual 2](https://media.miele.com/downloads/d4/ba/00_C7F13838588B1EDFB69238983ACAD4BA.pdf#page=52)). Övriga direkta poster granskades och behölls.
- **Referenser:** 21/21 mål verifierade mot befintlig Lokalise-ägare, inklusive två gemensamma ägarenheter. Platshållaravvikelser 0; tomma mål 0; pluralnycklar 0; samtliga 120 är `is_unverified=false`.
- **Källuppföljning:** positionerna 35 368–35 375 saknar aktiv nod i exakt sökväg för aktuell Core-revision. Raderna är dokumenterade med full nyckel och befintlig översättning; inget nytt aktivt förslag läggs till förrän referens/ny källväg hittas.
- Fullständiga texter, skäl och status per nyckel finns i `rows.md` och `review-rows.json`.

## Verktyg och TMX

`svlang svengelska` och `svlang skrivregler` kördes endast på svenska måltexter och passerade utan flaggor. Hunspell-SV flaggade facktermen “Termocentrifugering”, men Mieles svenska dokumentation belägger termen; inga verktygsfel som motiverar ordlisteändring identifierades.

Kanonisk HA-TMX ligger direkt i roten av `yeager/swedish-tm`. Den ändrade översättningen för `starch_stop` synkades till befintlig TMX-enhet; övriga kontrollerade värden lämnades oförändrade. De åtta gamla källvägarna behölls enbart som historik och två referenser representeras av gemensamma ägare. Format/XML validerat; 64 400 TU. SHA-256: `b5b7fabd555d4fb9f93a0250ddf028631be2e40d4153c7bc0549da3e4ab08c12`

Core-granskningen fortsätter; nästa position **35 438**. Positionen är en indexmarkör och inte ett mått på återstående ogranskade nycklar.
