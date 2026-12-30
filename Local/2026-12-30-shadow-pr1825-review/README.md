# Shadow PR 1825

PR https://github.com/shadow-maint/shadow/pull/1825 är redan sammanslagen. Aktuell master innehåller båda rättningarna.

Granskningen omfattade två användningsmeddelanden för newuidmap och newgidmap. GID respektive UID stämmer nu med källtexten och platshållarna är konsekventa. Ingen ytterligare ändring behövs i dessa rader.

msgfmt, l10n-lint och svlang passerade utan fel eller varningar i det avgränsade underlaget. Hunspell markerade tekniska UID/GID och deras svenska platshållarvarianter. De är avsiktliga. Terminologibank och tillgängliga TMX-minnen kontrollerades. Inga exakta engelska TM-träffar hittades. CI för PR:n rapporterade godkända kontroller.
