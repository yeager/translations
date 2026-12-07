# Rhythmbox — master — svensk radgranskning

- Damned Lies: [Rhythmbox / master / po / Svenska](https://l10n.gnome.org/vertimus/rhythmbox/master/po/sv/).
- Aktuell POT hämtad 2026-12-07; 982 poster, SHA-256 `bf5f3c7b0051b0657d2cf66ea8987f36537d4cb5829e39de6ffb9b9be66bd4fa`. GNOME-källgren `master`, commit `66e639ad344a0adf62e847037a6a49df2376c231`.
- Damned Lies före uppladdningen: 982 översatta, 0 fuzzy, 0 oöversatta. Slutresultat: 982/0/0.
- De 971 äldre posterna var redan radgranskade; 11 nya poster i aktuell POT granskades 2026-12-07. Sju av de nya svenska formuleringarna rättades och fyra befintliga var godtagbara. Inga nya översättningar behövdes.
- Två tidigare granskade rättelser bevarades: `10 % av avgiften …` och `GStreamer-insticksmoduler …`. Den aktuella serverfilen hade regressionsvarianter. Totalt skiljer sig 9 poster från aktuell PO: 7 rättelser av nytillkomna rader och 2 återställda tidigare godkända rättelser.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Validering

- `msgcmp` mot aktuell POT: godkänd.
- `msgfmt --check --check-format --statistics`: godkänd, 982 översatta meddelanden.
- `l10n-lint --language sv --reference latest.pot` (utan `--gtk`): 0 fel, 9 varningar och 45 informationsnotiser. Inga nya fynd jämfört med den tidigare granskade filen. Undantagen är dokumenterade i [lintbedömningen](review-2026-12-07/l10n-lint-review.json): korrekta svenska pluralformer, den lokaliserade Beatles/ABBA-exempelposten, sångtiteln “Honey, Honey”, ZIP+4-postnumret och informativa accelerator-/identitetsnotiser.
- Egen kontroll: 148 formatposter och 981 markupposter kontrollerade; 0 avvikelser. Inga icke-latinska acceleratorer förekommer.
- Hunspell-SV kontrollerades på samtliga 11 nytillkomna rader och de två återställda rättelserna. De 10 flaggade orden är tekniska namn eller korrekta fackmässiga sammansättningar; inga vanliga svenska stavfel hittades. Se [undantag](review-2026-12-07/hunspell-exceptions.md).

## GNOME-TM

- 1 003 granskade käll-/målpar verifierades i `sv-gnome.tmx`; 1 002 enheter lades till och en felaktig tidigare `GStreamer-instick`-träff skrevs över.
- TMX validerades som XML och Gitleaks fann 0 hemligheter. Pushad direkt till `yeager/swedish-tm` `main`, commit [`b1b85c5`](https://github.com/yeager/swedish-tm/commit/b1b85c59885bc4c17d088bd9faae42fade5eff1c). Remote-huvudets TMX-blob verifierades identisk.

## Damned Lies

**Uppladdad 2026-12-07** med kommentaren `Granskad och klar`, åtgärd [1584316](https://l10n.gnome.org/vertimus/rhythmbox/master/po/sv/#1584316). Färsk API-statistik och aktivitetssidan visar 982/0/0. Den sammanslagna filen matchar den granskade filen semantiskt.

## Filer

- Original före ändring: [rhythmbox.master.sv.original-2026-12-07.po](rhythmbox.master.sv.original-2026-12-07.po)
- Granskad PO: [rhythmbox.master.sv.reviewed-2026-12-07.po](rhythmbox.master.sv.reviewed-2026-12-07.po)
- Unified diff: [rhythmbox.master.sv.review-2026-12-07.diff](rhythmbox.master.sv.review-2026-12-07.diff)
- Aktuell POT: [rhythmbox.master.latest-2026-12-07.pot](rhythmbox.master.latest-2026-12-07.pot)
- Radgranskning av nya rader: [row-review-new-entries.json](review-2026-12-07/row-review-new-entries.json)
- Källkod: [MPD-inställningar](review-2026-12-07/source-context/mpdserver-config.ui), [MPD-serverplugin](review-2026-12-07/source-context/mpdserver.py), [pluginmetadata](review-2026-12-07/source-context/mpdserver.plugin.desktop.in)
- Formatkontroller: [formatvalidering](review-2026-12-07/format-validation.json), [l10n-lint](review-2026-12-07/l10n-lint.json), [lintbedömning](review-2026-12-07/l10n-lint-review.json)
- Stavningskontroll: [flaggar](review-2026-12-07/hunspell-review-batch-unknown.txt), [dokumenterade undantag](review-2026-12-07/hunspell-exceptions.md)
- Inskickning: [API före uppladdning](review-2026-12-07/api-preupload-live.json), [aktivitet efter uppladdning](review-2026-12-07/activity-after-upload.html), [sammanslagen PO](review-2026-12-07/merged-1584316.po), [verifiering](review-2026-12-07/upload-verification.json)
- TM: [uppdateringsrapport](review-2026-12-07/tm-update-report.json)
