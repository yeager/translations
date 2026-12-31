# Strata – svensk lokalisering, PR 10838

PR https://github.com/Niko1221/Strata/pull/10838 uppdaterades med d6fccb774daa87639845c0456355310982f84005. Upstream main vid sammanslagningen var 0ad1f3d24c201765f14a0946cff9b4547b2c0daf. Tidigare PR-head var e4aaf3d2c80137d8c23cca2b6bfcc5bd3409bcf5.

Katalogerna innehåller svenska filer och motsvarande engelska källor från den inskickade revisionen. Webbkatalogen finns som web-en.json och web-sv.json. build.py kontrollerar nycklar och formatmarkörer och bygger en granskningskatalog. I s2463 är {1} en engelsk pluraländelse som det befintliga testet uttryckligen kräver att andra språk utelämnar.

## Kontroller

- TypeScript-kontroll och Vite-bygge passerade.
- 49 riktade Node-tester och 6 Python-tester passerade. Ytterligare 14 katalog- och korttester passerade efter rättning. UI-katalogtestet passerade efter rättning.
- Den breda npm-testkörningen före de sista rättningarna rapporterade 6 239 godkända, 77 misslyckade och 919 överhoppade. Fyra lokaliseringsfel rättades och deras riktade tester kördes om. 47 fel återkom i en separat körning på upstream main. Övriga fel gällde Chromium och det saknade strata-cards-programmet. Chromium startade inte heller vid omkörning med lokalt Chrome. Hela sviten kördes inte om efter rättningarna. Harness saknades i testmiljön.
- L10n-lint granskade 7 342 textformer och rapporterade 1 fel och 55 varningar. Felet gäller den avsiktligt borttagna engelska pluraländelsen i s2463. Varningarna innefattar bland annat versaler och skiljetecken i UI-fragment. Svlang, Hunspell, svensk FOSS-termbank och 15 svenska TMX-minnen användes som stöd. Träffar i dessa verktyg kräver kontextuell bedömning. Gitleaks fann inga läckor i leveransmappen.
- PR:n var öppen och mergeable vid återläsning. GitHub rapporterade mergeStateStatus UNSTABLE och inga checkresultat vid kontrollen. Godkännande och sammanslagning återstår.

Projektets bidragsregler anger högst 15 filer och 600 rader utan godkänt ärende. Den befintliga PR:n överskrider gränsen och kan därför avvisas av projektets intagskontroll. Ingen mänsklig slutgranskning av samtliga rader har verifierats.
