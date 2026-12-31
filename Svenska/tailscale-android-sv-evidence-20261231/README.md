# Tailscale Android – svensk granskning

[PR 906](https://github.com/tailscale/tailscale-android/pull/906) uppdaterades till 6c8f7b9bc20a778a8c33b2b73f1d2f96a1a5e073. Svenska resurser innehåller 354 matchande strängar. De sju övriga engelska strängarna är markerade som ej översättningsbara.

Fyra formuleringar och ett listvärde granskades särskilt. Bland annat återställdes ett exempel i fältet för autentiseringsnyckeln och termen för delad VPN-tunnel förtydligades. Svenska XML-filer och korrigeringar finns här.

Msgfmt passerade. L10n-lint rapporterade noll fel och sju varningar. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. XML och formatplatshållare kontrollerades. Android SDK saknades lokalt, så appen byggdes inte. Det tidigare issuebot-larmet gällde ärendeautomation.
