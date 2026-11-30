# QA-granskning

- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference source.pot`: 0 fel/varningar.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållare (`$api_provider`, båda förekomsterna), HTML-taggar och URL:er jämfördes mot källa: identiska. Inga acceleratorer eller genvägar förekommer. Inga tre identiska bokstäver i följd.
- Swedish TM: exakta `Search GIFs`-träffar granskades och användes konsekvent; homonymträffen `Term` → `Period` avvisades i sökordskontext. Inga maskinöversättningar godkändes automatiskt.
- Hunspell-flaggar (dokumenterade falsklarm): `Landkod` är svensk sammansättning; `YY` är ett bokstavligt landkodsexempel; `220px`, `90px`, `2MB`, `5MB` och `8MB` är kravbundna format- och storleksvärden.
- Crowdin efter korrigering: 29/29 förslag verifierade, 100 % översatt, 0 % godkänt; QA 12 passerade och 17 stavningsflaggor. Samtliga 17 är produktnamn, API-termer, länknamn eller tekniska formatvärden som manuellt jämförts och behållits med avsikt. Crowdin-flaggorna ska inte förväxlas med godkända strängar.
- Sju länketiketter putsades efter första QA-rundan genom att ta bort blanksteg runt ankartexten; URL:er och taggar bevarades.
