# QA-granskning

- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference source.pot`: 0 fel/varningar.
- `svlang svengelska`: inga anglicismer. `svlang skrivregler`: inga skrivregelfel.
- Hunspell-flaggor är literalvärdena `none`, `year`, `week`, `auto`, outlet-ID:n, produktnamnet Versatile Banner samt sammansättningen `Font Awesome-ikon`; de har jämförts mot källa och komponentkontext.
- HTML-taggar, kodvärdet `*`, URL, outlet-ID:n, cookie-värden och `auto`-värden jämfördes: oförändrade. Inga acceleratorer eller platshållare förekommer. Inga tre identiska bokstäver i följd.
- Swedish TM: inga kontextuellt tillämpliga exakta träffar användes; inga maskinöversättningar godkändes automatiskt.
- Crowdin verifierade 33/33 strängar (100% översatt, 0% godkänt). QA: 28 passerade, 5 stavningsflaggor. Flaggorna gäller endast literalvärden, outlet-ID:n och produktnamn.
- Två rättelser efter första QA-rundan bytte de sammansatta `huvudtextfärg` till den naturligare frasen `Färg på banderollens huvudtext`.
