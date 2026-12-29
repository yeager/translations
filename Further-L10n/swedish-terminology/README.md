# Svensk lokalisering – gemensam terminologi

`terminology.tsv` och `terminology.json` samlar projektens termval med
sammanhang. `contextual-terms.tsv` innehåller kompletterande beslut.
Exempelvis betyder *image* containeravbildning i Dockge och bild i LobeHub.

Kör `python3 swedish-l10n-terminology/build.py` från arbetsytans rot för att
bygga om listan och kontrollera exakta gränssnittsetiketter i de lokala
projektkatalogerna. `review-leads.json` innehåller förslag till granskning,
inklusive legitima skillnader mellan substantiv, verb och fackområden.
Automatisk likhet räcker inte för att ändra en översättning.

`changes.tsv` och `changes-followup.tsv` dokumenterar de riktade ändringarna.
LobeHubs patch verifierades lokalt för 27 919 poster. Lint rapporterar även
avsiktligt tomma källvärden och ett blanksteg som saknade översättningar.
Inga ändringar skickades till LobeHubs befintliga PR.
