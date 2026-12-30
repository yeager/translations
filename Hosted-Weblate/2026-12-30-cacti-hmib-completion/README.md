# Cacti Host MIB – svensk komplettering

270 poster med tom måltext eller fuzzy-markering i katalogbilden fick svenska granskningsförslag i tre batcher. Källtexterna återfanns i pluginrevision 1bb11181b80b6d582c87cb52ac6368747acbb972. source-evidence.json innehåller filnamn, rader och hashvärden.

Weblates API svarade HTTP 520 vid förhandskontrollen. Inga av dessa förslag har skickats in. preflight.py jämför med levande poster när API:et fungerar, och submit.py kräver en godkänd förhandskontroll samt kontrollerar måltexten igen före uppdatering och återläsning.

Msgfmt och l10n-lint kördes för alla tre batcher. Svlang, Hunspell, FOSS-termbanken och 15 svenska översättningsminnen användes som stöd. Varningar och termträffar finns i respektive rapport. Tekniska identifierare och frågeoperatorer behölls där de behövs.
