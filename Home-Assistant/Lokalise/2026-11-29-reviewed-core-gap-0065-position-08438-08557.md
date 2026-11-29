# Home Assistant Core – granskning batch 65

Granskade Lokalise-positioner **8438–8557** (120 rader).

- 31 direkta källmatchningar, 55 live-referenser och 34 äldre källvägar som mappades till 29 aktuella ägare. Samtliga 55 referenser och 34 historiska mappningar matchade engelsk källa och svenskt mål efter synkning. Tomma mål 0; platshållaravvikelser 0.
- 11 översättningstexter ändrades, sparades och API-återlästes (inklusive uppdatering av den aktuella scrape-ägaren och två äldre nycklar). Ändringarna visas i `-changes.json`; exakta återläsningar finns i `-readback.json`.
- `svlang` hittade inga skrivregelfel eller anglicismer. Hunspell-flaggarna för produktnamn, tekniska termer och `Ljusstyrkeläge` kontrollerades manuellt. Den etablerade sammansättningen `ljusstyrkeläge` har lagts till i båda Hunspell-ordböckerna via [verktygs-PR #4](https://github.com/yeager/hunspell-sv/pull/4); ingen paketrelease gjordes.
- Lokalise tillåter innehållsuppdatering men avvisade markering av granskad status med HTTP 403 (`No permission to update translation status`). Textändringar återlästes; flaggan `is_reviewed` kunde inte sättas.
- Ett engelskt källtextfel i Reolink webhook-beskrivningen rapporterades som källfix i [PR #195329](https://github.com/home-assistant/core/pull/195329); PR-grenen delar upp satsradningen och meningsfragmentet. Inga andra källkodsfel hittades i batchen.

Nästa Lokalise-position: **8558**.
