# GNOME System Monitor — main — gränssnitt

- **Damned Lies före granskning:** 380 översatta, 0 fuzzy, 0 oöversatta.
- **Aktuell POT:** hämtad 2026-12-02. GNOME-aktivitetssidan visar senaste malluppdateringen 2026-12-01; 380 poster.
- **Aktuell PO:** hämtad från Damned Lies före granskningen och jämförd mot den senaste POT-filen.
- **Källkod:** `gnome-system-monitor`-grenen `main`, commit `3bbdbfce03fd378cceb024346eecbdb08642f093`; användes för att kontrollera bland annat processminnesfält och datumformat.
- **GNOME-aktivitet:** <https://l10n.gnome.org/vertimus/gnome-system-monitor/main/po/sv/>
- **Granskning:** alla 380 aktiva poster radgranskade. 74 befintliga översättningar rättades; inga nya översättningar behövdes.
- **Lokal slutstatus:** 380 översatta, 0 fuzzy, 0 oöversatta. Ingen fil skickades till GNOME.
- **Terminologi:** `Resident Memory` blev ”Fysiskt minne”; `Private Clean/Dirty` och `Shared Clean/Dirty` förtydligades som oförändrat respektive ändrat minne. `Show network totals in bits` översattes med ”den totala mängden nätverkstrafik i bitar”.
- **Validering:** `msgcmp` godkänd; `msgfmt --check --check-format` godkänd; katalogen matchar aktuell POT exakt. Egen kontroll: 0 platshållar-, plural-, markup-, radbrytnings- eller acceleratorfel; inga nordiska acceleratorer. `l10n-lint --language sv --reference` utan `--gtk` flaggar fyra avsiktligt lokaliserade `strftime`-format som printf-platshållarfel; se nedan. Med just den regeln avstängd: 0 fel och 3 dokumenterade varningar.
- **Datumformatundantag:** engelska `%l∶%M %p` (12-timmarsformat) ändras till svenskt 24-timmarsformat `%H∶%M`. Källkoden skickar strängarna till `e_utf8_strftime_fix_am_pm()` i `src/legacy/e_date.c`; `%l` och `%p` är därför `strftime`-direktiv, inte printf-platshållare.
- **Pluralvarningar:** `%u hr`, `%u min` och `%u sec` har identiska svenska former eftersom förkortningarna `tim`, `min` och `sek` inte böjs efter antal.
- **Hunspell-SV:** svensk `sv_SE`-ordlista användes. Flaggade poster kontrollerades manuellt; de är produkt-/protokollnamn, giltiga facktermer och sammansättningar eller tokenfragment från acceleratorer och formatsträngar. Inga vanliga stavfel hittades. Se [HUNSPELL-UNDANTAG.md](HUNSPELL-UNDANTAG.md).
- **Översättarmetadata:** Daniel Nylander `<gnome@danielnylander.se>`, 2026-12-02.
- **Status:** klar lokalt, ej inskickad.

## Filer

- [Originalfil före granskning](gnome-system-monitor.main.sv.original.po)
- [Granskad fil](gnome-system-monitor.main.sv.reviewed.po)
- [Unified diff](gnome-system-monitor.main.sv.review.diff)
- [Senaste POT](gnome-system-monitor.main.latest-2026-12-01.pot)
- [l10n-lint-resultat](l10n-lint-final.json)
- [l10n-lint-resultat med dokumenterat formatundantag](l10n-lint-with-known-format-exception.json)
- [Egna formatkontroller](custom-validation.json)

## Inskickning 2026-12-02

- Damned Lies-aktivitet: https://l10n.gnome.org/vertimus/gnome-system-monitor/main/po/sv/
- Kommentar: `Granskad och klar`
- Statistik efter uppladdning: 380 översatta, 0 fuzzy, 0 oöversatta.
- Rättade befintliga strängar: 74.
- Sammanslagen PO-fil matchar granskad fil semantiskt: ja. `msgcmp` och `msgfmt --check --check-format`: godkända.
- Uppladdningsbekräftelse: `submission.json`; sammanslagen PO: `gnome-system-monitor.main.action-uploaded.merged.po`.
