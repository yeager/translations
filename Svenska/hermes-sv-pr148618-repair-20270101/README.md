# Hermes Agent – svensk webböversättning

PR: https://github.com/NousResearch/hermes-agent/pull/148618

Uppdaterad till e4e3172cadd94102164382fe075a9acaa0db24a4. Sammanfogade upstream 0d0a50342cb759cc3a25bb28be21496f4e1e36ed, löste konflikter i MCP- och sessionssidorna och lade till 63 svenska nycklar. Granskningsfilen visar källtext och måltext för dessa nycklar. Övriga PR-ändringar ingår i upstream-diffen.

Kontroller
- Webbsidans typkontroll och 96 testfiler med 674 tester godkända.
- Oxlint mot upstream rapporterade inga nya varningar eller fel.
- Formatkontrollen med msgfmt godkänd. l10n-lint rapporterade 0 fel och 2 skiljeteckensvarningar där källans kolon ersatts med meningsgräns.
- svlang, skrivregler och svengelska körda. Hunspell-träffar omfattar kodidentifierare, produktnamn och böjningar. TM- och termträffar är för manuell bedömning och bekräftar inte översättningarnas riktighet.
- Svenska nycklar och platshållare kontrolleras av nytt lokaletest. GitHub rapporterade MERGEABLE men BLOCKED vid kontrollen. Ingen genomförd CI-körning visades då.
