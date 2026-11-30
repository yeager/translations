# Discourse Core release: batch 122 (2026-11-30)

## Resultat

- Komponent/fil: Core `release`, file ID `2371`. 32 källsträngar radgranskades. En av strängarna har två pluralformer, alltså 33 aktiva textformer.
- Alla 33 former lästes tillbaka från Crowdin API med rätt pluralkategori. Två egna förslag förbättrades efter den första uppladdningen: `250072` använder nu **AI-förfrågningar** och `250106` **Kopiera svaret i råformat**. De äldre, ännu inte godkända förslagen togs bort.
- Inga godkännanden ändrades (0 före och efter). TMX-kontrollen gav inga exakta måltextträffar.

## Validering

- `msgfmt --check --check-format`: passerad; pluralformerna använder svensk pluralregel (`one`/`other`).
- `l10n-lint --language sv --glossary ...`: 0 fel och 0 varningar. Verktyget noterar en informationsrad om avsiktligt olika singular- och pluralöversättningar för “See %{count} new log(s)”.
- `svlang svengelska` och `svlang skrivregler`: passerade. Hunspell flaggar `indatatoken` och `utdatatoken`; de är korrekta svenska sammansättningar och dokumenteras i `batch-122-hunspell-exceptions.txt`.
- Platshållare, siffror, enheter (`s`, `ms`), `#` och pilordningen kontrollerades. Inga avvikelser eller tredubbla bokstäver. HTML, länkar och acceleratorer förekommer inte i batchen.

## Crowdin QA

- `250044`: Spellcheck found 2 possible errors: "indatatoken", "utdatatoken"

Övriga strängar i batchen har inga Crowdin-QA-flaggor.

## Status efter uppladdning

Core `release`: 14,816/21,503 fraser översatta (62 % enligt Crowdins progressfält); 6,687 fraser återstår. 91,275/145,569 ord är översatta och 6,339 fraser godkända. QA: 13,956 passerade och 874 misslyckade.

## Underlag

Källsnapshot, sträng-ID:n, förslag, granskad PO, formatkontroller, TM-kontroll, Hunspell-undantag, uppladdningskvitton, återläsning, godkännandestatus före/efter, Crowdin QA, progress och korrigeringsunderlag finns i katalogen med prefixet `batch-122`.
