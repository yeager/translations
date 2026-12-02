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

## Insändningsstatus

Ingen uppladdning har gjorts. Aktivitetssidan visar inga aktuella åtgärder och meddelar att en autentiserad användare måste vara medlem i svenska teamet för att skicka en ny åtgärd. Detta är den exakta externa spärren; katalogen är därför markerad som färdig men blockerad i inventeringen.

## Filer

- Original från Damned Lies: `endeavour.main.help.sv.original.po`
- Granskad fil: `endeavour.main.help.sv.reviewed.po`
- Unified diff: `endeavour.main.help.sv.review.diff`
- Senaste POT: `endeavour.main.help.pot`
- Radgranskningslogg: `review-audit.tsv`
- Upstream-commit: `upstream-commit.txt`
## Live-status 2026-12-02

Damned Lies API returnerar HTTP 404 för komponentens endpoint. Uppladdningsbarhet och aktuell status kan därför inte verifieras.
