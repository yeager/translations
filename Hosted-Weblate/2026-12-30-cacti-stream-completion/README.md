# Cacti Stream – svensk komplettering

Alla 349 poster med saknad måltext eller fuzzy-markering i den hämtade katalogbilden fick svenska granskningsförslag. De delas i fyra batcher med targets- och review-filer. Källtexterna återfanns i Stream-revision ca4f4eb4cb28c47673dcab9882e78f3ec378f3b1. Filhashar och rader finns i source-evidence.json. Textmatchning visar förekomst, inte automatiskt att varje översättning är korrekt.

För batch 000 verifierades 96 uppdateringar genom återläsning. Fyra API-anrop misslyckades med HTTP 520 och kunde inte återkontrolleras. Batcherna 100, 200 och 275 är lokala förslag. Weblates API svarade HTTP 520 vid förhandskontrollen, så dessa har inte skickats. Förhandskontroll och jämförelse med levande måltexter krävs före publicering.

Msgfmt passerade för alla fyra batcher. L10n-lint rapporterade inga fel och totalt 17 varningar, främst skiljetecken och versalisering. Svlang, Hunspell, FOSS-termbanken och 15 svenska översättningsminnen användes som stöd. Svlangs naturlighetspoäng är osäker för tekniska etiketter och identifierare. Terminologiträffar behöver bedömas i sammanhanget.
