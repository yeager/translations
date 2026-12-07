# Evolution — master/po

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/evolution/master/po/sv/>
- Status: **Granskning pågår**; inget har skickats till Damned Lies.
- Aktuell POT: 6 350 aktiva poster, skapad 2026-12-06 17:43 UTC; SHA-256 `a1548cd53465aaa4370f430fecf541692ac7ff8d61516bd593ef7126348f3b9a`.
- Källkod: Evolution `master`, commit `bdb13228a0f7369c813e79c4a3c90833dd390ce8`.
- Damned Lies före arbetet: 6 262 översatta, 72 fuzzy, 16 oöversatta (6 350 totalt).
- Lokal fil efter denna batch: 6 350/0/0. Alla 88 öppna poster har granskats: 16 tidigare oöversatta översattes och 72 fuzzy-poster rättades. Dessutom återanvändes 61 exakt matchande rättningar från den tidigare lokala granskningen. Vid den här källkontrollen gjordes fler tydliga korrigeringar av tidigare formuleringar, bland annat acceleratorer, pluralformer, tidformat, en PGP-fråga och exempel-URL. Totalt skiljer 163 aktiva poster från aktuell PO.
- **Katalogen är inte färdiggranskad:** 139 unika poster har radgranskats i den här omgången; 6 211 befintliga poster återstår att radgranska. Tekniskt komplett mot POT är inte samma sak som fullständigt språkgranskad.
- Validering av ändringsmängden: `msgcmp --use-fuzzy` godkänd; `msgfmt --check --check-format` godkänd (6 350 översatta); platshållar-, markup-, radbrytnings- och acceleratorjämförelser utan avvikelser. `l10n-lint --language sv --reference latest.pot --skip-fuzzy` har 0 fel och 24 varningar. Varningarna gäller svensk gemen i veckodagar och enheter, giltigt identiska svenska pluralformer, samt URL-kontroller för ett avsiktligt översatt exempel och nakna protokollscheman; de redovisas i `refresh-2026-12-07/l10n-lint-final.json` och granskas vidare med katalogen.
- Hunspell-SV kontrollerad med `hunspell -d sv_SE -l`; godtagna tekniska former, sammansättningar och acceleratorfragment finns i [undantagslistan](hunspell-sv-undantag-2026-12-07.md).
- GNOME-TM uppdaterad med 145 käll-/målpar i `gnome:reviewed/evolution/master/po`; 14 tidigare projektpar ersattes. Direktpushad till GitHubs `main` i commit `b706c60002ab683614316f3ba78b047a3b5448ec`. TMX: 328 044 enheter, 166 024 unika EN–SV-par, SHA-256 `28b014a86ffeda2d5176dcb8ef154b380d6b4fb0a7029b751209f89383dfe920`; gitleaks hittade inga hemligheter.
- `Last-Translator` i granskningsfilen: Daniel Nylander <gnome@danielnylander.se>.
- Ändringsfiler: [original](evolution.master.sv.original-2026-12-07.po), [granskad batchfil](evolution.master.sv.reviewed-2026-12-07.po), [diff](evolution.master.sv.review-2026-12-07.diff). Underlag och valideringsresultat finns i `refresh-2026-12-07/validation.json`.
