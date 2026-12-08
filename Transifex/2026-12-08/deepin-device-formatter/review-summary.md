# Deepin Device Formatter – granskning av svenska rader

Alla 23 aktuella rader fanns redan i lokal TMX med status reviewed-and-read-back daterad 2026-12-07; live API-källor och översättningar matchade samtliga. Undvek därför dubbelgranskning och kontrollerade särskilt formatsträngar och fält mot aktuell källkod på linuxdeepin/dde-device-formatter. Fyra fel/formuleringar rättades och skickades till Transifex: Format successful → Formateringen lyckades, Label → Volymetikett, %1 Encrypted → Krypterad volym (%1) och %1 Volume → Volym (%1). Källkoden visar att %1 är formaterad datastorlek; de gamla översättningarna gjorde storleken till en krypterad/volym-märkt enhet. Volymetikett bekräftas av svensk MintStick-terminologi.

API-readback bekräftar 23/23 värden exakt och inga tomma översättningar. Försök att sätta Transifex reviewed=true för 23 rader returnerade HTTP 403 permission_denied; därför är endast den lokala granskningen dokumenterad där. msgfmt --check --check-format passerar, l10n-lint har 0 fel/0 varningar och svlang ger 10/10; Hunspell flaggar inga ord.

TMX i yeager/swedish-tm uppdaterades på main, commit e48860ef. Underlag: before.json, review-proposal.json, write-readback.json, readback.json, review-flag-response.json och dde-device-formatter-reviewed.sv.po.
