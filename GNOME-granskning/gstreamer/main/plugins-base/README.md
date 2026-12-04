# GStreamer — `main/plugins-base` (sv)

- **Damned Lies:** [GStreamer plugins-base, main, svenska](https://l10n.gnome.org/vertimus/gstreamer/main/plugins-base/sv/)
- **Status före ändring:** API 2026-12-04 visade 236 översatta, 1 fuzzy och 1 oöversatt.
- **Senaste POT:** hämtad från Damned Lies API 2026-12-04; 238 aktiva poster, `POT-Creation-Date: 2026-11-30 12:11+0000`. Alla 238 nycklar matchar den granskade filen.
- **Senaste radgranskning:** 2026-11-22. Eftersom granskningen gjordes inom 14 dagar upprepades den inte. Den granskade filen kontrollerades mot den senaste POT-filen; samma 238 källnycklar finns kvar.
- **Ändringar:** 1 ny översättning (`OGM text` → `OGM-text`) och 1 fuzzy-översättning rättad (`The light source indicates the kind of light when capturing an image` → `Ljuskällan anger typen av ljus när en bild tas`). Totalt 2 ändrade poster.
- **Källkod:** `OGM text` är en textningsformatetikett för `application/x-ogm-text` i [`descriptions.c`](https://gitlab.freedesktop.org/gstreamer/gstreamer/-/blob/main/subprojects/gst-plugins-base/gst-libs/gst/pbutils/descriptions.c#L282). Ljusbeskrivningen hör till taggen `capturing light source` i [`tags.c`](https://gitlab.freedesktop.org/gstreamer/gstreamer/-/blob/main/subprojects/gst-plugins-base/gst-libs/gst/tag/tags.c#L168).
- **Slutlig statistik:** 238 översatta, 0 fuzzy och 0 oöversatta.

## Validering

- `msgcmp` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference <latest POT>` (utan `--gtk`): 0 fel och 0 varningar; 10 informationsnotiser om oförändrade tekniska etiketter och skiljetecken.
- Egen kontroll av PO/POT-nycklar, pluralformer, platshållare, markup, URL:er och acceleratorer: 0 avvikelser.
- `hunspell -d sv_SE -l`: flaggade endast `OGM-text`; det är en avsiktlig svensk sammansättning med formatnamnet OGM.
- GNOME-TM innehåller alla 238 unika käll-målpar; inga nya TM-poster behövdes.

## Inskickning

Uppladdad till Damned Lies 2026-12-04 med kommentaren `Granskad och klar` (åtgärd [1583682](https://l10n.gnome.org/vertimus/gstreamer/main/plugins-base/sv/#1583682)). Den uppladdade PO-filen matchar den granskade filen; den sammanslagna filen matchar alla 238 nycklar och översättningar, med 238/0/0. API-statistiken var tillfälligt cachad vid 236/1/1 direkt efter uppladdningen; aktivitetssidan och den nedladdade sammanslagna filen bekräftar 238/0/0.
