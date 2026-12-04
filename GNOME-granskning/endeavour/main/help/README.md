# Endeavour — svensk hjälp, main

- GNOME Damned Lies: https://l10n.gnome.org/vertimus/endeavour/main/help/sv/
- Källkod: https://gitlab.gnome.org/World/Endeavour, gren `main`
- Upstream-commit: `78fedbbe1b345848fd9091f63ef27142a1d764db`
- POT-datum: `2026-11-10 11:47+0000`
- POT SHA-256: `6412bab0c829fa60bd2d9fb90b723626d8900ba003cb91e88e2c707f9a25b0e6`
- Granskad: 2026-11-30

## Resultat

Radgranskade alla 86 aktiva PO-poster mot senaste POT och hjälpsidorna i upstream. Katalogen är komplett före och efter granskningen: 86 översatta, 0 fuzzy och 0 oöversatta. Rättade 46 befintliga översättningar; inga nya strängar behövdes. Granskningen omfattade även översättarkrediterna; befintliga namn och kontaktuppgifter bevarades.

Granskningen använde GNOME-TM och GNOME-terminologin för bland annat `header bar` → **rubrikrad**, `sidebar` → **sidopanel**, `task list` → **uppgiftslista** och `due date` → **förfallodatum**. Källtext och användargränssnittet i aktuell upstream-kod kontrollerades vid tvetydigheter.

## Validering

- `msgfmt --check --check-format`: godkänd.
- `msgcmp` mot senaste POT: godkänd.
- `l10n-lint --language sv`: 0 fel, 0 varningar.
- Egen XML-, markup-, attribut- och platshållarkontroll: 0 avvikelser; engelska hjälpsidor parsades som XML.
- `hunspell -d sv_SE`: körd på alla översatta strängar. Godtagna namn/termer: `Discourse`, `Endeavour`, `Matrix-kanalen` och `pilikonen` (sammansättning för pilikon).
- `yelp-check` och `itstool` är inte installerade; XML och markup kontrollerades separat.

## Filer

- Original från Damned Lies: `endeavour.main.help.sv.original.po`
- Granskad fil: `endeavour.main.help.sv.reviewed.po`
- Unified diff: `endeavour.main.help.sv.review.diff`
- Senaste POT: `endeavour.main.help.pot`
- Radgranskningslogg: `review-audit.tsv`
- Upstream-commit: `upstream-commit.txt`

## Inskickningsstatus

Uppladdad till GNOME Damned Lies 2026-12-04 med kommentaren **Granskad och klar** (åtgärd [1583738](https://l10n.gnome.org/vertimus/endeavour/main/help/sv/)). Aktuell POT kontrollerad 2026-12-04 (SHA-256 `52e530c42ee633a64bc145e46e5bbce57a29274298e79f3e7296c4a6e4f6de38`); statistik 86/0/0. 46 befintliga översättningar rättades och inga nya strängar behövde översättas. Den inskickade sammanslagna PO-filen matchar den granskade filen exakt; `msgfmt --check --check-format` godkändes. l10n-lint: 0 fel och 0 varningar; XML, markup, platshållare och formatkontroller godkända.
