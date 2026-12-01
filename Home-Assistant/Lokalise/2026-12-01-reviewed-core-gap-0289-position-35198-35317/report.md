# Home Assistant Core – batch 0289

- **Positioner:** 35 198–35 317 (120/120). Nästa position: **35 318**.
- **Källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.
- **Källstatus:** 120 direkta strängar; inga referenser, inga saknade källvägar. Samtliga 120 hade tidigare rapportspår; historiska värdeskillnader har jämförts med tidigare snapshot. Äldre ändringar återfinns redan som sparade och API-verifierade; gamla API-skrivningar upprepades inte.
- **Lokalise:** 10 måltexter korrigerades och lästes tillbaka. Samtliga 120 API-lästes tillbaka och står verifierade (`is_unverified=false`). Tomma 0; pluralnycklar 0; platshållaravvikelser 0.
- **Ändringar:** `sweat onions` → ”Svettad lök”; `tagliatelli_fresh` → ”Färsk tagliatelle”; Mieles ullprogram → ”Ylle”/”Ylle (handtvätt)”; yam → ”Jamsrot” med korrekta böjnings-/styckningsformer; fasen `dispensing` → ”Dosering”; `finished` → ”Klar”; `machine_iron` → ”Varmmangeltorrt”. Fullständiga gamla och nya texter per nyckel med motivering finns i `rows.md` och `review-rows.json`.

## Verktyg och källunderlag

- `svlang svengelska`: inga träffar. `svlang skrivregler`: inga fel. Naturlighetsanalys 9/10; sällsynthetsflaggor ”svettad”, ”stryktorrt” och ”varmmangeltorrt” är fack-/produkttermer.
- Hunspell flaggade ”Svettad” och ”Varmmangeltorrt”; dessa är belagda fackord och godkänns i sammanhang. Övriga rapporterade flaggor gäller egennamn/produktnamn som Teltow, Tilapia, Uonuma Koshihikari och Wuchang samt sammansättningar; inga stavfel identifierades. Inga ordlisteändringar behövdes; `jamsrot` finns redan i Hunspell. Önskade fackord `svettad` och `varmmangeltorrt` är belagda trots flagga och lämnades utan generell frekvenslistregistrering.
- Svenska källor: [Sveriges Radio om att svetta lök](https://www.sverigesradio.se/artikel/6026569), [Cambridge English–Swedish: yam = jamsrot](https://dictionary.cambridge.org/dictionary/english-swedish/yam), [Svensk ordbok om jams/jamsrot](https://spraakbanken.gu.se/resurser/data/karp/so-2009-webbversion/jams.html), [Mieles svenska program ”Ylle (handtvätt)”](https://www.miele.se/category/1015696/tvattmaskiner?page=1), [Mieles svenska torrhetsgrader](https://media.miele.com/downloads/56/6a/00_96106EC61D151EDBB6E0D14203DF566A.pdf#page=25). Källan bekräftar även tagliatelle som svensk brukad stavning; ingen osäker termuppföljning återstår i denna batch.
- FOSS-terminologins HA-glossarium saknar Miele-specifika termer; ingen direkt TBX-post styr dessa ändringar.

## TMX

Uppdaterad enbart root-TMX `sv-home-assistant-core-lokalise-verified-canonical-2026-11-30.tmx` i `yeager/swedish-tm`. Samtliga 120 poster synkade med API-readback och märktes med aktuell källa/verifieringsdatum; 10 svenska segment uppdaterade; verifieringsmetadata uppdaterad på samtliga 120 poster. Validator: **64 400 poster**, 63 217 Lokalise-ID:n och 1 183 äldre ID:n. SHA-256 `36703655cee7bf1cae8c11dcb31a25c5ffb2d7cc4f7d1c7f7c5419f6ede02a6d`.

## Fortsatt status

Core-granskningen pågår; den är inte klar. Nästa råindexposition är **35 318**. Råindexpositioner kan innehålla redan hanterade poster och ska inte tolkas som antal kvarvarande strängar.
