# Woodpecker – svensk kontextgranskning

Den engelska källan motsvarar Woodpecker-revision
d10bd41a2b261045a296c574c175b45fca2920da. Den jämfördes även med den
lokala källkopian. sv.json innehåller hela den svenska katalogen med
502 meddelanden. build.py återskapar den från sv-baseline.json.

Fyra ändringar dokumenteras i changes.json. Statusarnas ordval och
godkännandeknappen kontrollerades mot PipelineStatusIcon.vue och Pipeline.vue.
Beskrivningen av tillåtna insticksmoduler för hemligheter kontrollerades
mot SecretEdit.vue, där fältet redigerar en lista över avbildningar.
terminology.tsv samlar de använda termerna.

Msgfmt och svlang-konsistens passerade. L10n-lint rapporterade 0 fel
och 4 varningar, bland annat skiljetecken och ett avsiktligt felmeddelande.
Vue I18n renderade alla 502 meddelanden utan fel eller varningar.
Svlang, hunspell-sv, swedish-foss-terminology och 15 svenska
översättningsminnen kördes. Träffarna är stöd för manuell bedömning.
Gitleaks fann inga träffar.

Weblates projekt kräver kontakt för att lägga till svenska. Ingen
uppladdning eller PR gjordes i denna granskning.
