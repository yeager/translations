# Planner — svenska, master/po

- GNOME-aktivitet: https://l10n.gnome.org/vertimus/planner/master/po/sv/
- Källkod: https://gitlab.gnome.org/World/planner/ (commit `faa058f8bc15eace3df9006d9a4cf39e7aa5c4e3`)
- Granskad: 2026-12-03T11:51+01:00
- POT SHA-256: `b2c532be3bdcc24d357aabd89de01d1f70cfa6be9277ebfc6953cd8b347f4549`
- Original PO SHA-256: `37f7d66549f3745c816a4773b54c57e15728c838d33643737f5798adc5b00d0e`
- Granskad PO SHA-256: `2adc00609921885a2040b09c50dc78461fda9a6a3b0474ef8e3daa3556a89f49`
- Statistik före granskning: 521 översatta, 0 luddiga, 0 oöversatta.
- Statistik efter granskning: 521 översatta, 0 luddiga, 0 oöversatta.
- Ändrade befintliga översättningar: 88. Nya översättningar: 0.
- Hela katalogen radgranskad mot aktuell POT och källkod.

## Validering

- `msgfmt --check --check-format`: godkänd.
- `msgcmp reviewed.po latest.pot`: godkänd.
- Egna kontroller av platshållare, markup, radbrytningar och acceleratorantal: 0 fel.
- `l10n-lint` utan `--gtk`: 0 fel, 2 varningar från giltiga formatdelar `%dd` och `%dd %dh`; detaljer finns i `l10n-lint.txt`. De två pluralformerna med `%d` verifierades mot aktuell källkod.
- `hunspell -d sv_SE`: 52 förekomster/27 unika undantag; dokumenterade i `hunspell-exceptions.md`.
- Granskade strängar lades till GNOME-TM; 522 termposter verifierade, se TMX-uppdateringsrapporten.

Filer: `planner.master.sv.original.po`, `planner.master.sv.reviewed.po`, `planner.master.pot`, `planner.master.sv.review.diff`, `review-audit.json`, `l10n-lint.txt`, `hunspell-unknown.txt`, `hunspell-exceptions.md`.

## Inskickning

- Inskickad till Damned Lies 2026-12-03 med kommentaren ”Granskad och klar” (åtgärd 1583319).
- API-statistik efter inskickning: 521 översatta, 0 luddiga, 0 oöversatta.
- Både uppladdad PO och sammanslagen PO verifierades mot den granskade filen. Se `upload-2026-12-03/submission-verification.json`.
