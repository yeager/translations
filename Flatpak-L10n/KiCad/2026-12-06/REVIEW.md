# KiCad svensk l10n-granskning — 2026-12-06

## Omfattning

Granskade Hosted Weblate-komponenterna `master-source`, `v9`, `v10` och `glossary`. Jämförde gemensamma källsträngar mellan versionerna för att undvika dubbelarbete: master-katalogens överlapp med v10 var redan komplett före arbetet; endast saknade/nya master-strängar fylldes på.

## Resultat och inskickning

- `master-source`: 14 488/14 488 aktiva strängar översatta; 0 fuzzy; 0 saknade inklusive pluralformer. Full PO uppladdad via Weblate API, revision `57d63df3cde42f460eb82e54183159123ff58f89`.
- `v10`: fullständig svensk katalog efter komplettering; 11 678 översatta strängar; 0 fuzzy/tomma; uppladdad via API.
- `v9`: fullständig svensk katalog efter komplettering; 10 124 översatta strängar; 0 fuzzy/tomma; uppladdad via API.
- `glossary`: kompletterade oförändrade tekniska standardtermer och skickade upp via API.

## Kontroller

`msgfmt --check-header --check-domain --statistics` godkände master-katalogen: 14 488 översatta meddelanden. `l10n-lint` för master: 0 fel, 156 varningar. Kvarvarande varningar är bland annat projektets tekniska ord, inkonsekvent interpunktion och vissa källtexter med avsiktliga mellanslag. De två XML-/markup-problemen i hjälpdokumentation rättades; exempel i KiCad-regelspråk behåller nu exakt källans tekniska identifierare. Svenska TM och FOSS-terminologiresurser användes som stöd; stavningskontroll användes och resterande flaggor granskades som huvudsakligen tekniska namn/termer.

Weblate visar för master 100 %, 0 fuzzy och 140 felande kvalitetskontroller. Den exporterade PO-filen har 26 tomma singulära `msgstr`-fält på pluralposter, men båda `msgstr[0]` och `msgstr[1]` är ifyllda; inga aktiva poster saknar svensk text.

## Filer

`*.sv-api-original.po` är serverexport före ändring, `*.sv-reviewed.po` är lokalt granskad fil och `*.sv-api-final.po` är export efter inskickning. JSON-filer innehåller Weblate-status och l10n-lint-resultat. Stora gemensamma TM- och terminologidatabaser kopieras inte hit.

## KiCad v10 follow-up review (2026-12-06)

A focused second pass over the already complete `sv` catalog corrected 12 clear issues in the saved final export: terminology for the issue tracker, technical identifiers in DRC documentation, spelling/grammar in labels and dialogs, and source punctuation. The complete revised catalog is `v10.sv-quality-reviewed.po`; its exact 12-entry diff is `v10-quality-review-diff.json`.

Validation: `msgfmt --check-header --check-domain --statistics` passes with 11,678 translated messages and no fuzzy or empty active entries. `l10n-lint` reports 104 warnings and one escaped-newline mismatch in a long existing expression-functions help string. The warning/error is in that entire inherited help string, not a syntax error in the PO; the catalog was not uploaded while this structural discrepancy remains to be reviewed. `svlang skrivregler` reports 0 findings on changed text; Hunspell candidates are recorded in `v10-quality-hunspell.txt` for manual interpretation.

The Weblate live API returned HTTP 429 with a retry delay of 12,660 seconds during this pass. Therefore current server status and upload are pending; the prior saved API export is the basis for this local review.
