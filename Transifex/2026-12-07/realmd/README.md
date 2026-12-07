# realmd – svensk radgranskning

Granskade samtliga 144 rader i resursen `o:freedesktop:p:realmd:r:master`, inklusive redan översatta strängar. Ändrade 113 måltexter. Alla 144 måltexter lästes tillbaka från Transifex API och jämfördes exakt.

Terminologi: *Kerberos-sfär* följer befintlig verifierad svensk Transifex-TM-användning; *domän* används där källan uttryckligen säger domain. CLI-alternativ och konfigurationsidentifierare bevarades. Exakta källtextträffar i TM: 0. Alla platshållare kontrollerades.

- Granskningsflagga: 144/144 markerade efter API-försök.
- l10n-lint: 0 fel, 0 varningar.
- `msgfmt --check`: godkänd, 144 poster.
- svlang: inga anglicismer. Två skrivregelträffar på `sssd` i `sssd.conf` är identifierar-falsklarm.
- Hunspell-träffarna är tekniska sammansättningar, protokollnamn, CLI-flaggor och konfigurationsnamn; inga vanliga svenska ordstavfel återstod.
