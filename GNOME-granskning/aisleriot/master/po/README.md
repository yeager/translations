# Aisleriot — svenska, master/po

- GNOME-modul: [Aisleriot](https://l10n.gnome.org/module/aisleriot/)
- Svensk aktivitet: [master/po/sv](https://l10n.gnome.org/vertimus/aisleriot/master/po/sv/)
- Källkod: [GNOME/aisleriot](https://gitlab.gnome.org/GNOME/aisleriot), granskad commit `51e1d770ceddfa7ee0fd775f7d59bbe4858ab87a`
- Senaste mall enligt aktivitetssidan: 670 poster, uppdaterad 2026-12-01; POT-filens inbäddade `POT-Creation-Date` anger 2025-06-24. POT-nycklarna matchar ändå katalogen exakt. POT SHA-256: `ea47544b5d01355d4750ccbb7096b437e5c936c22554bb687b5d9b3a7067df65`.
- Originalfilens SHA-256: `d0ff64e72ef4e01dbe9a327b5730ab5599f88a7ed89bb3f45c74333ac849d15a`.
- Granskningsdatum: 2026-12-02.

## Resultat

Samtliga 670 aktiva strängar har granskats rad för rad mot den aktuella POT-filen. Statistik före granskning: **670 översatta, 0 fuzzy, 0 oöversatta**. Efter granskning: **670 översatta, 0 fuzzy, 0 oöversatta**.

- Nya översättningar: **0**.
- Rättade befintliga översättningar: **105**.
- Granskade strängar: **670**.
- GNOME TM: 638 exakta källtextträffar användes som jämförelsestöd; varje rad bedömdes i sammanhang och inget förslag godkändes automatiskt.
- Terminologi för patiensnamn, kortbuntar och utdelning finns i `GNOME-granskning/TERMINOLOGI.md`.

## Validering

- `msgcmp` mot aktuell POT: godkänd; nycklarna matchar.
- `msgfmt --check --check-format --statistics`: godkänd, 670 översatta meddelanden.
- `l10n-lint --language sv --reference … --format json`: **0 fel, 0 varningar, 13 informationsnotiser**. Notiserna gäller bland annat lokala acceleratorer, oförändrade egennamn, avsiktlig beskrivande översättning av det föråldrade spelnamnet “Gypsy”, bindestreck för N/A och två skilda etiketter med/utan avslutande blanksteg som används vid strängsammansättning.
- Platshållare, markup, URL:er, radbrytningar och acceleratorantal jämförda: inga avvikelser. Inga nordiska bokstäver används som acceleratorer.
- Hunspell-SV: okända tokens granskade; rimliga spel-, teknik- och sammansättningsundantag dokumenteras i `hunspell-exceptions.md`.

Uppladdad till Damned Lies 2026-12-02 med kommentaren ”Granskad och klar” (åtgärd 1583169). Aktivitetssidan visar 670/0/0; den sammanslagna PO-filen matchar den granskade filen exakt.
