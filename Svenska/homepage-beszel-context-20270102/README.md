# Homepage Beszel context review

At Homepage revision 8e5e8de0a5ee5942abf9ef3125ad2a91d59d4a6f, the Beszel widget displays memory and disk usage as percentages and temperature in Celsius. The Swedish labels now read Minne, Diskanvändning and Temperatur.

The full local catalog is included. changes.json records the three edits. The changed entries were checked with msgfmt, l10n-lint, svlang, Hunspell, Swedish FOSS Terminology and Swedish TM. These checks do not establish full visual UI correctness.

The pinned Uptime Kuma widget also calculates incident age in hours but appends the source unit m. This source-code discrepancy remains for upstream investigation. The Swedish unit was left unchanged.

No PR or Crowdin submission was made because the project requires personal human review and submission.
