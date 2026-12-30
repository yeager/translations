# ComfyUI – krediter och abonnemang

123 svenska texter för påfyllning, betalning, abonnemang och budgetgränser kompletterades i PR 17064. Commit 5238b2eaf960a633ac473f2fb3b9b098ef3c8c30 återlästes och jämfördes byte för byte.

Msgfmt, l10n-lint, svlang, Hunspell, svensk FOSS-terminologi och svenska översättningsminnen användes. Platshållare och pluralavgränsare matchar källtexten. Lint rapporterade noll fel och 16 interpunktionsvarningar, främst där engelska kolon ersattes med svenska meningar.

Den äldre PR-revisionens huvudkatalog har efter denna ändring 1 098 saknade nycklar. Uppdatering mot upstream, nodeDefs och fullständig UI-testning återstår. Bygg- och betalningsflöden har inte körts.
