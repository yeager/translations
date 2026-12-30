# xl-Pipette, PR 1

Granskning av svenska po/sv.po mot källkoden vid 3266347659ace71f297c0a675461542799e512d5.

Fyra ändrade poster för att förtydliga palettskapande och ordning, använda svenskt decimaltecken och förtydliga beskrivningen av färgomfång. Uppdaterad commit finns i submission.json.

msgfmt godkänd. l10n-lint på ändrade poster gav noll fel och en varning om procentavstånd i OKLCH-texten. svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd för manuell bedömning. Tekniska namn gav stavningsträffar. TM-kontrollen gav inga matchningar. 52 tester för färger, paletter och sökning godkändes. Full testsamling kunde inte slutföras eftersom GTK:s asyncio-integration fastnade i denna miljö.
