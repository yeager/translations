# moserial — hjälp (master)

**Status:** radgranskad lokalt och komplett; inte inskickad till Damned Lies.

- GNOME-aktivitet: [moserial/master/help/sv](https://l10n.gnome.org/vertimus/moserial/master/help/sv/)
- POT: hämtad 2026-12-02 kl. 13:45 Europe/Stockholm (`moserial.master.help.pot`)
- Aktuell statistik före granskning: 82 översatta, 0 fuzzy, 0 oöversatta av 82.
- Slutstatistik: 82 översatta, 0 fuzzy, 0 oöversatta.
- Nya översättningar: 0. Rättade befintliga översättningar: 56.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.
- Källkod kontrollerad för gränssnittsetiketter, bland annat `CR+LF end`, `Stream to Record`, `Received ASCII/HEX` och `Sent ASCII/HEX`. Två källmeningar säger felaktigt ”When recording begins” om filöverföring/mottagning; översättningen återger sammanhanget. En annan källmening om mottagna data hänvisar till ”Sent ASCII/HEX”; etiketterna bevarades enligt moserials gränssnitt.
- GFDL-standardstyckena jämfördes med GNOME:s befintliga svenska TM och granskades för innehållsöverensstämmelse; rättade bland annat saknat avslutande ”AND/OCH”. Översättningar av licenstext är inofficiella; den engelska texten är styrande enligt [GNU:s policy](https://www.gnu.org/licenses/old-licenses/gpl-2.0-translations.html).

## Validering

- `msgcmp` mot aktuell POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference <latest.pot>`: 0 fel, 0 varningar; kvarvarande informationsnivånoteringar gäller ändrad ordningsföljd runt DocBook-taggar, ett oförändrat författarnamn och licensstyckets fortsättande skiljetecken. `--gtk` användes inte.
- Platshållare, DocBook-taggar och synliga radbrytningar: godkända.
- Hunspell: `hunspell -d sv_SE -l`; signaler granskade och dokumenterade i [hunspell-undantag.md](hunspell-undantag.md).
- Gitleaks: inga läckor hittades i modularkivet eller GNOME-TM-filen.
- GNOME-TM uppdaterad: 71 nya käll-/målpar lades till; 10 av katalogens 81 innehållssträngar fanns redan med exakt samma granskade par. Se [TM-uppdateringsrapporten](tm-update-report.json).

## Filer

- Original: [moserial.master.help.sv.original.po](moserial.master.help.sv.original.po)
- Granskad: [moserial.master.help.sv.reviewed.po](moserial.master.help.sv.reviewed.po)
- Diff: [moserial.master.help.sv.review.diff](moserial.master.help.sv.review.diff)
- POT: [moserial.master.help.pot](moserial.master.help.pot)
- Validering: [validation.json](validation.json), [l10n-lint.json](l10n-lint.json), [format-compare.json](format-compare.json), [hunspell-unknown.txt](hunspell-unknown.txt)

## Inskickning 2026-12-02

- Damned Lies-aktivitet: https://l10n.gnome.org/vertimus/moserial/master/help/sv/
- Kommentar: `Granskad och klar`
- Statistik efter uppladdning: 82 översatta, 0 fuzzy, 0 oöversatta.
- Rättade befintliga strängar: 56.
- Sammanslagen PO-fil matchar granskad fil semantiskt: ja. `msgcmp` och `msgfmt --check --check-format`: godkända.
- Uppladdningsbekräftelse: `submission.json`; sammanslagen PO: `moserial.master.action-uploaded.merged.po`.
