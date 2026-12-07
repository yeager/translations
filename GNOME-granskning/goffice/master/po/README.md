# GOffice — master/po (sv)

- Status: **Granskning pågår**. Inget har skickats till Damned Lies.
- Aktivitet: <https://l10n.gnome.org/vertimus/goffice/master/po/sv/>.
- Senaste POT hämtad 2026-12-07 02:42 UTC: 1 825 aktiva strängar; SHA-256 `d00c869b9a23eb891efbf67f5dab3e23e1a08fd7c141d2757177a970ca9d37d2`.
- Källkod: `master`, commit `3d9fd73c7b56652d5604c322d701b1f5e7f56e70`.
- Damned Lies före ändringarna: 1 823 översatta, 2 fuzzy, 0 oöversatta. Lokal katalog efter arbetet: 1 825 översatta, 0 fuzzy, 0 oöversatta.
- Denna omgång löste de två fuzzy-strängarna om bildens bredd och höjd. Källkoden bekräftar att `-1` använder bildens inbyggda mått och att `0` gör att bilden inte ritas. Två relaterade etiketter för logaritmisk passning lokaliserades också efter kontroll av källkommentaren och plugindefinitionen.
- 17 tidigare dokumenterade rättningar återanvändes från den lokala granskningen så att de inte går förlorade när aktuell upstream-PO hämtas. 13 av dessa saknades i live-PO och återfördes. De omfattar bland annat `plugin` → `insticksmodul`, acceleratorer och procentformat.
- 21 strängar är därmed tidigare eller nu radgranskade; **1 804 av 1 825 återstår**. Katalogen är inte färdiggranskad.
- Validering: `msgfmt --check --check-format` godkänd; `msgcmp --use-fuzzy` mot senaste POT godkänd; egen kontroll av formatplatshållare, markup, acceleratorer och bildmåttens `-1`/`0` godkänd; Hunspell-SV hittade inga fel i granskad löptext. `l10n-lint` rapporterar 0 fel och 1 varning. Varningen gäller den korrekta sammansättningen i lands-/valutanamnet “Sierra Leone, leone”; övriga informationsnotiser gäller widgetlängd, oförändrade tekniska/valutanamn och etiketten `_Text:`.
- GNOME-TM synkad med de 21 tidigare och nytillkommet granskade paren. Felaktiga log-fit-förslag ersattes och fyra dubblettposter togs bort; gruppen `gnome:reviewed/goffice/master/po` verifierades utan dubbletter.
- TMX-commit: `e97eb6c092a948dc5480e9208b471a209c2be57a`; SHA-256: `0bfc481934b6bd7981d6c4dce332d87839dbf2f1df632cee785aeada8f9686d5`.
- `Last-Translator` i granskningsfilen: Daniel Nylander <gnome@danielnylander.se>.
- Filer: [original](goffice.master.sv.original-2026-12-07.po), [granskad fil](goffice.master.sv.reviewed-2026-12-07.po), [diff](goffice.master.sv.review-2026-12-07.diff), [ändringslista](changed-entries-2026-12-07.tsv), [statistik och validering](stats-2026-12-07.json), [källkodskontext](source-context-2026-12-07.md), [TM-uppdatering](tm-update-2026-12-07.json).
