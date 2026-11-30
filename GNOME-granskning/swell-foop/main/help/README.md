# Swell Foop — svensk hjälp, main

- GNOME Damned Lies: https://l10n.gnome.org/vertimus/swell-foop/main/help/sv/
- Källgren: `main`, GNOME/swell-foop commit `54b16cdd56133ce5c7dc0e0b5797833c8b4df52e`
- POT-datum: `2026-11-17 05:34+0000`
- POT SHA-256: `a345ae34f11df4690bebce13cc8a106db12ff0e6c40de898508c064385d648fe`
- Granskningsdatum: 2026-11-30

## Resultat

Radgranskade samtliga 72 aktiva poster mot senaste POT och hjälpsidorna i aktuell källkod. Inga oöversatta eller fuzzy-strängar återstår. Rättade 22 befintliga svenska översättningar; inga nya översättningar behövdes. Den aktuella svenska PO-filen innehöll dessutom 50 inaktuella poster som inte finns i senaste POT; de ligger kvar som inaktuella i den granskade filen.

Ingen uppladdning till GNOME har gjorts.

## Terminologi

- `game board` → **spelplan** i den löpande texten; menyetiketten `Board size` följer Swell Foops gränssnitt: **Brädstorlek**.
- `titlebar` → **titellist** enligt GNOME:s termlista.
- `High Scores` → **Poänglista**, `Setup` → **Konfiguration**, `Appearance` → **Utseende**, enligt spelets svenska gränssnitt.
- `tile` → **bricka** och `space bar` → **blanksteg**.

## Validering

- `msgcmp` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference <senaste POT>`: 0 fel, 0 varningar.
- Egen jämförelse av markup, platshållare och formatmarkörer: godkänd för alla 72 poster.
- Hjälpsidornas engelska XML-filer: välformade.
- `hunspell -d sv_SE`: körd på alla översatta strängar. Undantag: `Erkännande-DelaLika` (lokaliserat CC-licensnamn), `titellist` (etablerad GNOME-term), `Swell Foop`, `Roopa` och `GNOME` (namn), samt `external`, `figures`, `md5`, hashen och `start-game.png` i en icke-visad bildreferenspost.
- `yelp-check`/`itstool` finns inte installerade; XML- och markupkontrollerna kördes separat.

## Filer

- Originalfil från Damned Lies: `swell-foop.main.help.sv.original.po`
- Granskad fil: `swell-foop.main.help.sv.reviewed.po`
- Unified diff: `swell-foop.main.help.sv.review.diff`
- Aktuell POT: `swell-foop.main.help.pot`
- Radgranskningslogg: `review-audit.tsv`
- Upstream-commit: `upstream-commit.txt`
