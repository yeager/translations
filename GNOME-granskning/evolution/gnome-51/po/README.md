# Evolution — gnome-51/po (granskning pågår)

- Aktivitet: https://l10n.gnome.org/vertimus/evolution/gnome-51/po/sv/
- Gren: `gnome-51`; senaste POT hämtad 2026-12-05, SHA-256 `9056add6d7fa9cb8178fd3427986df35060d6323371e43401b5be093a3512812`.
- Status före arbete enligt API och aktivitetssida: 6 388 översatta, 0 fuzzy, 0 oöversatta. Senaste POT och lokal fil har 6 388 aktiva poster.
- Radgranskning: 89 av 6 388 poster granskade hittills; 6 299 återstår. Hela katalogen är alltså **inte färdiggranskad**.
- Ändringar i kandidatfilen: 0 nya översättningar, 89 korrigerade befintliga poster. Ändringarna omfattar språk-/formatfel, acceleratorer, datumformat och en illustrativ URL.
- Validering av katalogens format: `msgcmp --use-fuzzy` godkänd; `msgfmt --check --check-format` godkänd; `l10n-lint --language sv --reference <senaste POT>` (utan `--gtk`) rapporterar 0 fel och 27 varningar; separat kontroll av aktiva POT-nycklar, platshållare, pluralformer, markup, vinkelparenteser, radbrytningar och nordiska acceleratorer godkänd.
- Hunspell-SV (`hunspell -d sv_SE -l`): 1 005 unika flaggade tokens i hela katalogen. De ändrade raderna gav tre flaggade ord: produktnamnet `Pretty Good Privacy`, den svenska pluralformen `memon` och den tekniska sammansättningen `grupprogramsviten`. Övriga fynd är kategoriserade i [undantagsrapporten](hunspell-undantag-2026-12-05.md) och finns i [listan](hunspell-unknown-2026-12-05.txt); de innehåller bland annat tidszonsnamn, protokoll, produktnamn, inställningsnycklar, filformat, sökord och korrekta sammansättningar. Inga Hunspell-förslag applicerades automatiskt.
- Lintvarningarna är granskade: svenska veckodagsnamn och tidsenheter skrivs med liten begynnelsebokstav; vissa plurala former är identiska på korrekt svenska (`evenemang`, `år`, `utkast`, `Signerare`); URL-regeln feltolkar källsträngar som nämner protokollen `http://` och `https://`; längdvarningen gäller en beskrivande översättning av CA-tillit.
- Inskickning: ingen. Aktivitetssidan varnar för parallellt arbete på `master` och anger att endast en gren bör ha aktivitet åt gången. Dessutom återstår 6 299 rader i den lokala granskningen.
- GNOME-TM: de 89 granskade posterna har lagts till som en partiell, separat granskningsmängd; 90 TM-enheter verifierade. 19 tidigare granskade Evolution-enheter harmoniserades. Commit `d8a73971683a9f466b5cbfc3c9814a6f6df7803e` på `yeager/swedish-tm` main. Oklara eller ännu ogranskade rader har inte lagts till.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Filer

- Original PO före ändring: [evolution.gnome-51.sv.original.po](evolution.gnome-51.sv.original.po)
- Kandidat PO med de hittills granskade ändringarna: [evolution.gnome-51.sv.reviewed.po](evolution.gnome-51.sv.reviewed.po)
- Unified diff: [evolution.gnome-51.sv.review.diff](evolution.gnome-51.sv.review.diff)
- Senaste POT: [evolution.gnome-51.latest-2026-12-05.pot](evolution.gnome-51.latest-2026-12-05.pot)
- Aktivitet och API-status: [activity-before-submit-2026-12-05.html](activity-before-submit-2026-12-05.html), [API-statistik](api-before-submit-2026-12-05.json), [API-åtgärder](actions-before-submit-2026-12-05.json)
- Stavningsundantag: [hunspell-undantag-2026-12-05.md](hunspell-undantag-2026-12-05.md)
- TMX-synkronisering: [tmx-update-report.json](tmx-update-report.json)
- Gitleaks: [kontroll av ändrade filer](gitleaks-changed-files-2026-12-05.json), 0 fynd.
- Validering: [l10n-lint](l10n-lint-after-review-2026-12-05.json), [strukturell kontroll](structural-check-2026-12-05.json), [Hunspell-SV](hunspell-summary-2026-12-05.json)
