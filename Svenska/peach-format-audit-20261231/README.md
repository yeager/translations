# Peach – svensk formatgranskning

En läsning av hela svenska kataloger i Weblate jämfördes med den engelska källan vid revision 945ae9bbcc3f6fb3a98271d8ac22a6a347497041. Inga avvikelser i de kontrollerade interpolationsuttrycken hittades i 13 183 poster. Täckningen finns i coverage.json.

En kompletterande lokal ögonblicksbild från de senast inskickade filerna granskades med l10n-lint, svlang, Hunspell, svensk FOSS-terminologi och 15 svenska översättningsminnen. Ögonblicksbildens ursprung anges i snapshot-sources.json och är inte en ny Weblate-export. Lint rapporterade 6 fel om radbrytningar och 1 599 varningar. För de sex posterna saknades inga kodmarkeringar i jämförelsen. Källornas styckeindelning kan skilja sig och bedömningen är inte en fullständig semantisk kontroll.

Kodmarkeringarna granskades separat. En förbättring av avatarbeskrivningen finns i den separata katalogen peach-avatar-correction-20261231 och väntar på Weblates anropsgräns.
