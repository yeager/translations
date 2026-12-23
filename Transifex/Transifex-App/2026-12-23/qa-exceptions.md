# QA-undantag — Transifex App, svenska

## Rättat i denna körning

- En sträng hade `<a>` som avslutande ankartagg. Svenskan ändrades till `</a>` och verifierades med exakt API-läsning. Samma engelska källa innehåller felaktigt `<a>` även som avslutande tagg.

## Verktygsflaggor efter kontroll

- `msgfmt --check --check-format`: käll- och målkatalogen passerar.
- `l10n-lint` utan `--gtk`: 8 390 poster, 0 tomma mål och 66 varningar. Varningarna gäller främst skiljetecken (25), avslutande skiljetecken (22), identiska svenska pluralformer (7), interpunktion (7), felaktigt käll-HTML (2), intervallstreck (2) och en dubblettflagga för etiketten `Team / {team}`. Svenska pluralformer som ser likadana ut är grammatiskt korrekta för `medarbetare`, `termer` och `platshållare`; dubblettflaggan avser etiketten och den dynamiska teamvariabeln.
- `l10n-lint` visar 2 HTML-fel eftersom två engelska källsträngar använder en extra öppnande `<a>` i stället för `</a>`. De svenska målen stänger ankartaggen korrekt. Källfelen kan inte åtgärdas i denna översättning.
- Fullfilens `hunspell-sv` och `svlang` ger många flaggor för kod, variabler, produktnamn och gränssnittsetiketter. Dessa är inte granskade ord för ord i detta kompletteringsjobb. Den ändrade strängen flaggar endast variabeln `styles`, som används i HTML-attributet.
- `svlang skrivregler` hittade inga skrivregelfel i den ändrade strängen. `svlang svengelska` hittade inga anglicismer där.
- Transifex API:t exponerar projektets 540 engelska ordlistetermer utan svenska motsvarigheter. Ingen osäker term- eller TM-träff användes. `l10n-lint --terminology` kördes.
- Den strukturella jämförelsen kontrollerade 8 501 pluralformer för tomma mål, ICU-variabler, printf-platshållare, markup, radbrytningar och URL:er. Inga oförklarade avvikelser återstår; två markupskillnader beror på de felaktiga engelska källtaggarna.
- Den svenska FOSS-TBX:n innehåller 325 971 engelska–svenska termpar. Åtta förekomster av `codec`, `decoder`, `plugin` och `accessibility` kontrollerades. Inga felaktiga val hittades; `premiuminsticksmodul` är ett korrekt sammansatt ord med `insticksmodul`.
