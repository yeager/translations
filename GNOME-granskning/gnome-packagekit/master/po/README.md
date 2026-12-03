# GNOME PackageKit — svenska, master/po

- GNOME-aktivitet: https://l10n.gnome.org/vertimus/gnome-packagekit/master/po/sv/
- Gren/domän: `master` / `po`
- Källkod: https://gitlab.gnome.org/GNOME/gnome-packagekit (revision `7342c47036f7af81201523fd633219304c4b0ae8`)
- Senaste API-POT SHA-256: `95a4db92ed2d575a3832230df1bf182cf00d649585bbcd53804da80682b9fff7`
- Ursprunglig PO SHA-256: `3896fb6fc25f8e4bf0a7a5b53c77f8000be09eba2eab25ee6f20791f59c0deca`
- Resultat före inskickning: **548/548 översatta, 0 luddiga, 0 oöversatta**.
- Ändringar: **185 befintliga översättningar rättade, 0 nya strängar**.

## Granskning och validering

Alla 548 aktiva poster jämfördes med senaste POT och granskades mot källkod där sammanhanget krävde det. Källkodsgenomgången klargjorde bland annat att `native packages` avser paket för datorns arkitektur. Produktnamn, söklägesvärden, statusmeddelanden, plurala former, acceleratorer och tekniska termer kontrollerades.

- `msgcmp`: godkänd mot aktuell POT.
- `msgfmt --check --check-format`: godkänd.
- Egen kontroll av nycklar, fullständighet, platshållare, markup, radbrytningar och nordiska acceleratorer: inga problem.
- `l10n-lint --language sv --reference …` (utan `--gtk`): 0 fel, 3 varningar. Varningarna gäller avsiktligt olika pluralformer på svenska, samma svenska ordform för `paket`, en menyetikett där citattecknet avslutar måltexten samt bindestrecket i postnumret `02110-1301` i GPL-adressen.
- `hunspell-sv`: 21 unika ordformer kontrollerades och dokumenteras i [hunspell-exceptions.md](hunspell-exceptions.md); inga automatiska ändringar.

Uppladdning verifierad 2026-12-03: Damned Lies-åtgärd **1583330**, kommentaren ”Granskad och klar”; aktuell statistik 548/0/0, uppladdad PO och sammanslagen PO matchar granskad fil exakt. GNOME-TM uppdaterad med 564 enheter (547 poster plus pluralformer; translator credits undantagna).

## Filer

- Före granskningen: [gnome-packagekit.master.sv.original.po](gnome-packagekit.master.sv.original.po)
- Granskad: [gnome-packagekit.master.sv.reviewed.po](gnome-packagekit.master.sv.reviewed.po)
- Diff: [gnome-packagekit.master.sv.review.diff](gnome-packagekit.master.sv.review.diff)
- POT: [gnome-packagekit.master.pot](gnome-packagekit.master.pot)
