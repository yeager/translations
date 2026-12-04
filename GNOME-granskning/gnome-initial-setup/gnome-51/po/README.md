# GNOME Initial Setup — svenska, gnome-51/po

- Damned Lies: https://l10n.gnome.org/vertimus/gnome-initial-setup/gnome-51/po/sv/
- Upstream: https://gitlab.gnome.org/GNOME/gnome-initial-setup, gren `gnome-51`
- Upstream-commit: `f64b18fd5cf2ae3d06fb74545de7edb9d9654448`
- POT-datum: `2026-11-25 13:08+0000`
- POT SHA-256: `a50925f1e69709af50019ad9a709e13895dee8f78875ee09574cfab935fd38e1`
- Granskad: 2026-11-30

## Resultat

Aktuell katalog har 144 poster: 144 översatta, 0 fuzzy och 0 oöversatta. Huvudgrenens svenska fil granskades 2026-11-23. För att undvika dubbelarbete återanvändes dess översättningar för de 20 poster vars engelska källnycklar matchar exakt; dessa svenska mål uppdaterades i gnome-51. Den enda grenunika nyckeln, `All done!`, kontrollerades mot `gnome-initial-setup/pages/summary/gis-summary-page.ui`; befintlig översättning **Allt klart!** bekräftades. Totalt 20 befintliga översättningar ändrades, inga nya behövdes.

## Validering

- `msgfmt --check --check-format`: godkänd.
- `msgcmp` mot senaste POT: godkänd.
- `l10n-lint --language sv`: 0 fel, 0 varningar; två informationsnotiser för acceleratormarkörer.
- Egna kontroller av C-format, `${NAME}`-platshållare och acceleratorer: 0 fel.
- `hunspell -d sv_SE`: körd. Godtagna signaler: acceleratorfragment `nvändarnamn`, `ortsätt`, förkortningen/identifieraren `UTC%:::z`, provsekvensen `abcd`, autentiseringstermen `realm`, produkt-/standardnamnen `GNOME`, `Mozilla Location Service`, `NAME`, `PRETTY_NAME`, markupattributet `href` samt ordet `installeraren` som återanvändes från den nyligen granskade huvudgrenen. Inga stavfel hittades.

## Arkivfiler

- Original: `gnome-initial-setup.gnome-51.sv.original.po`
- Granskad: `gnome-initial-setup.gnome-51.sv.reviewed.po`
- Unified diff: `gnome-initial-setup.gnome-51.sv.review.diff`
- POT: `gnome-initial-setup.gnome-51.pot`
- Radgranskningslogg: `review-audit.tsv`
- Upstream-commit: `upstream-commit.txt`

## Inskickningsstatus

Uppladdad till GNOME Damned Lies 2026-12-04 med kommentaren **Granskad och klar** (åtgärd [1583736](https://l10n.gnome.org/vertimus/gnome-initial-setup/gnome-51/po/sv/)). Aktuell POT kontrollerad 2026-12-04 (SHA-256 `a50925f1e69709af50019ad9a709e13895dee8f78875ee09574cfab935fd38e1`); statistik 144/0/0. 20 befintliga översättningar rättades och inga nya strängar behövde översättas. Den inskickade sammanslagna PO-filen matchar den granskade filen exakt; `msgfmt --check --check-format` godkändes. Validering från granskningen godkänd; aktuell POT matchar granskat PO och msgfmt är godkänt. Aktivitetssidan visade en varning om parallell aktivitet på en annan gren vid uppladdningen. Damned Lies accepterade ändå åtgärden; den granskade filen och den sammanslagna PO-filen har verifierats. Inga andra grenar har ändrats.
