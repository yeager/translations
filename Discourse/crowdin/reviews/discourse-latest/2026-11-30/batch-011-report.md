# Discourse Core latest: batch 11 — annonsinställningar och profilanmälan

- 32 nya strängar radgranskades mot färsk källa och kontext från Crowdin API; inga svenska förslag fanns. Samtliga laddades upp och återlästes.
- Översatta områden: GAM-annonsenheter, sökord, GTM-taxonomi, DFP/GAM-inställningar samt etiketter och bekräftelser för profilanmälan. Produktnamn och exempelvägar bevarades där kontexten krävde det.
- TM: inga exakta träffar i svenska TM-arkivet. FOSS-termkällan kontrollerades för sökord, taxonomi och moderator.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler` samt kontroller av platshållare, markup, exempelvägar och tredubbla bokstäver passerade. Hunspell/Crowdin QA flaggade endast dokumenterade produkt- och tekniktermer; se `batch-011-hunspell-exceptions.txt`.
- Underlag: färsk API-källa och översättningar, ID-lista, förslag, PO-fil, TM-resultat, kvitton och API-återläsning finns med prefixet `batch-011`.
