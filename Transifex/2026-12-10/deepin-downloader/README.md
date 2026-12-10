# Deepin Downloader: svensk radgranskning

Datum: 2026-12-10. Källa: live Transifex API och `linuxdeepin/deepin-downloader` 6.0.29.

Alla 463 rader i fyra resurser radgranskades: 463 översatta poster, 0 tomma. 52 rader rättades via API och varje ändring lästes tillbaka. Korrigeringarna omfattar felaktig text för dubblettnamn, tidskolumner, knappkommandot ”Töm”, frågevalet ”Fråga inte igen”, systemåtgärderna ”Stäng av” och ”Viloläge”, dubblerade omvänt snedstreck, bokstavliga `\n`-sekvenser samt inkonsekventa nedladdningsverb. Före/efter finns i `api-corrections-readback.json`; samtliga 463 radbeslut finns i `review.json`.

Ingen tidigare projektgranskning eller TMX-post fanns för Deepin Downloader. Exakta, kontextpassande TM-termer återanvändes där de fanns; bland annat `Empty` → `Töm` och `Do not ask again` → `Fråga inte igen`. En annan Deepin-komponent hade `Time deleted` → `Borttagen`; källkodskontexten här visar en tidskolumn, så den rättades till `Borttagningstid`.

Granskningsverktyg: `l10n-lint`, `svlang`, `hunspell-sv`, `swedish-foss-terminology` och `swedish-tm`. `msgfmt --check` passerade. l10n-lint rapporterade 0 fel och 9 varningar; samtliga gäller svensk punkt i fullständiga meningar som saknar slutpunkt i den engelska kommaskarven. `svlang` gav 10/10 i naturlighet och 0 skrivregelfynd. Hunspell hade inga okända ord. Platshållare och radbrytningar stämmer i samtliga rader.

De 463 TMX-enheterna lades till utan dubbletter i `yeager/swedish-tm` på `main`; GitHub-kvittot bekräftar exakt blob-SHA. Granskningsfilerna sparas i `yeager/translations` på `main`.

Transifex-kontot har översättarroll, så serverns granskningsflaggor står kvar på 0. API-ändringarna och efterföljande läsningar är verifierade.
