# Stavningsundantag för Vikunja

Hunspell körs med svensk `sv_SE`-ordlista. De här undantagen gäller den etablerade produkttermen `webhook` (oböjd form och svensk pluralböjning) samt det könsneutrala pronomenet `hen`. Variabler som `{created}`, `{count}`, `{webhooks}`, `{linkShares}` och `{link_shares}` tas bort från stavningsindatan och verifieras separat i formatkontrollen.

Översättningarna följer befintlig Vikunja-svenska för `webhook`, `länkdelning`, `kolumn` och `uppgift`. `bucket` kontrollerades i UI-koden och syftar på en Kanban-kolumn.
