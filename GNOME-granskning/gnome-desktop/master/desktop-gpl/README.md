# gnome-desktop — desktop-gpl (master)

**Status:** blockerad för extern juridisk språkgranskning. Inte färdiggranskad och inte inskickad.

- Damned Lies: [svensk aktivitetssida](https://l10n.gnome.org/vertimus/gnome-desktop/master/desktop-gpl/sv/)
- Gren: `master`
- Aktuell POT: `2026-12-01 11:02+0000`
- Aktuell statistik: 69 översatta, 0 fuzzy, 0 oöversatta av 69.
- Ändringar: 0. Ingen översättningsfil ändrades eller skickades in.

## Extern granskning krävs

Detta är GNU GPL version 2. Den svenska texten innehåller uppenbara språkfel och möjliga betydelseavvikelser i klausuler om rättigheter, skyldigheter, avgifter, garantier och skadestånd. Ett konkret exempel är ”Du äger utta en avgift”, där ordet `utta` är felstavat och meningen gäller villkor för avgiftsuttag. Även paragraf 7 har en bruten villkorssats. Ändringar av sådana formuleringar kan påverka juridisk innebörd; därför krävs granskning av en svensk-engelsk juridisk språkgranskare innan rättelser kan godkännas.

GNU anger att översättningar av GPL är inofficiella och att endast den engelska texten fastställer licensvillkoren. GNU:s policy beskriver även risken med juridiska felöversättningar och behovet av tvåspråkig juridisk expertis:

- [GNU: inofficiella GPLv2-översättningar och villkor](https://www.gnu.org/licenses/old-licenses/gpl-2.0-translations.html)
- [GNU FAQ: översättningar av GPL](https://www.gnu.org/licenses/gpl-faq.html#GPLTranslations)
- [GNU GPL version 2, engelsk originaltext](https://www.gnu.org/licenses/old-licenses/gpl-2.0.en.html)

## Validering av nuläget

- `msgcmp`: godkänd; alla poster matchar senaste POT.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference <latest.pot>`: 0 fel, 4 varningar. Bland annat en varning om dubbla `<quote>`-taggar i garantiklausulen; varningar om datum/adressformat och kolon lämnades oändrade.
- `hunspell -d sv_SE -l`: 42 tokenförekomster flaggade. Inga undantag godkända; rålista och notering finns bifogade.
- Egen markup-/platshållarjämförelse: 1 avvikelse(r), se `format-compare.json`.

## Arkiverade filer

- `gnome-desktop.master.desktop-gpl.sv.original.po` — aktuell svensk PO före eventuell ändring
- `gnome-desktop.master.desktop-gpl.pot` — senaste POT
- `activity.html` — aktivitetssida vid kontrollen
- Damned Lies modulsida: [gnome-desktop](https://l10n.gnome.org/module/gnome-desktop/)
- `validation.json`, `l10n-lint.json`, `format-compare.json` — kontrollresultat
- `hunspell-input.txt`, `hunspell-unknown.txt`, `hunspell-undantag.md` — stavningskontroll och ej godkända undantag

Ingen `reviewed.po` eller diff har skapats eftersom ingen korrigerad fil godkändes.
