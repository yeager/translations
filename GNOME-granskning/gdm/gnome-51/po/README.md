# GDM — svenska, gnome-51/po

- Damned Lies: https://l10n.gnome.org/vertimus/gdm/gnome-51/po/sv/
- Upstream: https://gitlab.gnome.org/GNOME/gdm, gren `gnome-51`
- Commit: `601a9510f0eba432903cf36d9c862f33041a7422`
- POT-datum: `2026-11-24 18:08+0000`
- POT SHA-256: `c5a3c865b46612009ea24519025a05a860ad2a2a725e93b31c30d17568b21da1`
- Granskad: 2026-11-30

## Resultat

Alla 118 poster finns både i huvudgrenens nyligen granskade katalog och i gnome-51 med exakt samma engelska källnycklar. För att undvika dubbelarbete återanvändes de fem rättelserna från GDM main-grenen (granskad 2026-11-24) i gnome-51. Efter ändringen: 118 översatta, 0 fuzzy och 0 oöversatta; 5 befintliga översättningar rättade, inga nya. Ingen annan sträng granskades om.

## Validering

- `msgfmt --check --check-format`: godkänd.
- `msgcmp` mot senaste POT: godkänd.
- `l10n-lint --language sv`: 0 fel och 0 varningar.
- Format- och acceleratorjämförelse: 0 avvikelser.
- `hunspell -d sv_SE`: körd på aktiva poster. Undantag: GDM/GNOME/PAM/XDMCP och dconf, `system-db`, `root`, `true`, CLI-ord och `--help`, översättningsbara sammansättningar/ordformer som `växlingsbar` och `autentiseringshjälpprocess`, samt hjälparsfragment från acceleratorer och formatsträngar. Inga stavfel hittades. Inaktuella PO-poster ingick inte i kontrollen.

## Insändningsstatus

Ingen uppladdning har gjorts. Damned Lies kräver autentisering och medlemskap i svenska teamet för att skapa en ny åtgärd. Katalogen är komplett lokalt men blockerad för insändning.

## Filer

- Original: `gdm.gnome-51.sv.original.po`
- Granskad: `gdm.gnome-51.sv.reviewed.po`
- Diff: `gdm.gnome-51.sv.review.diff`
- POT: `gdm.gnome-51.pot`
- Radgranskningslogg: `review-audit.tsv`
- Upstream-commit: `upstream-commit.txt`
## Live-status 2026-12-02

Damned Lies varnar för aktivitet på grenarna main och en gren utanför arbetsomfånget. gnome-50 är utanför arbetsomfånget; för att undvika parallell aktivitet avvaktar uppladdningen av gnome-51. Live-API 2026-12-02 visar 118/0/0 och uppladdningsåtgärd finns.
