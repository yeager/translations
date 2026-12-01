# GNOME Color Manager — master — svenska gränssnittet

- GNOME Damned Lies: [gnome-color-manager, master, svenska](https://l10n.gnome.org/vertimus/gnome-color-manager/master/po/sv/)
- Senaste POT hämtad 2026-11-25; SHA-256: `1121bd19b4820b0e87675bce8bc4f637bf5d025e54df29c216f332bbdeeff7f0`.
- Före granskning: 170 aktiva poster, 170 översatta, 0 fuzzy och 0 oöversatta.
- Efter granskning: 170 översatta, 0 fuzzy och 0 oöversatta. 0 nya översättningar; 51 befintliga strängar rättade.
- Alla 170 poster radgranskades. Rättningar omfattar ICC-profiltillstånd, färgprofilsmetadata, kommandoradsbeskrivningar, popuptexter och färgsensorbeskrivningar och naturlig svenska. Färgklassernas och ICC-termernas översättning följer källkommentarerna.
- `A scum dot...` har översatts som en bläckprick i mediets vita område enligt den tekniska uppströmskommentaren om tryckfärg i otryckta vita partier ([upstream-översättningsanteckning](https://lists.gnome.org/archives/commits-list/2015-January/msg01830.html)).
- Validering: `msgfmt --check`, `msgcmp`, platshållare, acceleratorer, markup och skandinaviska acceleratorbokstäver: godkända. Datumformatet har avsiktligt lokaliserats till svensk ordning och 24-timmarsklocka. `l10n-lint --language sv`: 0 fel, 0 varningar.
- Hunspell-sv: `hunspell -d sv_SE` körd. Rimliga undantag omfattar färgvetenskapliga standarder och förkortningar (CIE, ICC, sRGB, D50, XYZ, CMYK, Delta-E), profilmetadata (PNPID, TRC, VCGT), kolorimeter samt tekniska sammansättningar som färgomfångsvolym och gammatabell.
- Felaktiga tidigare TM-poster skrivs över, bland annat `Delta-E maximum`, `A scum dot...`, `Gray`, `Debugging Options` och den felaktiga skuggpunktsöversättningen.
- Last-Translator: Daniel Nylander <gnome@danielnylander.se>. Ingen ändring har skickats till GNOME.

## Filer

- [Original PO](gnome-color-manager.master.po.sv.original.po)
- [Granskad PO](gnome-color-manager.master.po.sv.reviewed.po)
- [Unified diff](gnome-color-manager.master.po.sv.review.diff)

## Validering inför inskickning (2026-12-01)

- Senaste POT: `gnome-color-manager.master.live-2026-12-01.pot` (170 poster; SHA-256 `1121bd19b4820b0e87675bce8bc4f637bf5d025e54df29c216f332bbdeeff7f0`). Den granskade filen matchar POT exakt.
- 51 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 22 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `ICC-profilinstallerare`, `kolorimeter`, `kolorimetern`, `XYZ`, `D50`, `CMYK`, `YCbCr`, `Yxy`, `HSV`, `CMY`, `PNPID`, `RMS`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583100). [Aktivitetssida](https://l10n.gnome.org/vertimus/gnome-color-manager/master/po/sv/). Den senaste sammanslagna filen `gnome-color-manager.master.po.merged-1583100.po` visar **170/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.
