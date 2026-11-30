# TM- och termbanksanteckningar

- Gick igenom relevanta Crowdin, Fedora, GNOME, XFCE, Ubuntu och Weblate PO-kataloger i det lokala `swedish-tm`-underlaget. Ingen exakt tidigare svensk översättning av Perspective-strängarna hittades. Därför användes inga TM-träffar automatiskt.
- Swedish FOSS Terminology (`termbank-flat.csv`) har bland annat posten `Plugin` → `Insticksmodul` med konfidens 1,0. Användarens uttryckliga termval följs i UI-texten. Termbanken har ingen särskild post för Perspective API:s toxicitetsmått.
- `toxicity` återges konsekvent som `olämpligt innehåll`/`olämplig` i den här funktionens moderationstext. `composer` blev `inläggsredigeraren` utifrån Discourse-kontext, inte musikbetydelsen av ordet.
- Produktnamnen `Discourse Perspective`, `Google`, `Perspective API` och URL:en bevaras. Inställningsnyckeln `` `perspective_backfill_posts` `` lämnas exakt oförändrad.
- Ingen separat `swedish-tm`-körbar fil finns installerad; TM granskades via de lokala PO-katalogerna enligt verktygsdokumentationen.
