# ComfyUI – felmeddelanden och kö

110 svenska värden kompletterades i PR 17064. Ändringen omfattar 29 kötexter och 81 fält i felkatalogen, inklusive återanvända meddelanden och länkade översättningar. Commit f542b891c63e99dbfec871097c61fd0982440472 återlästes byte för byte. Målen för de nya länkade översättningarna finns i den svenska katalogen.

Msgfmt, l10n-lint, svlang, Hunspell, svensk FOSS-terminologi och svenska översättningsminnen användes. Lint rapporterade 0 fel och en interpunktionsvarning. Platshållare och länkreferenser jämfördes. UI har inte körts.

Kontrollen gäller den äldre PR-revisionens engelska katalog. Uppdatering mot upstream och nodeDefs återstår.
