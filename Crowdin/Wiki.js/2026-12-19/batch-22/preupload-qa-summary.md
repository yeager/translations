# Crowdin QA före uppladdning

- De fyra nya prefixmeddelandena och DokuWiki/XWiki-hjälptexterna gav inga symbol-, format- eller variabelvarningar. XWiki-namnen `XWiki`, `Main` och `WebHome` gav enbart ordlisteflaggor och är avsiktliga namn; `Main.WebHome` återgavs oförändrat.
- Rättningen av `%`-escape-meddelandet validerades separat före uppladdning och gav noll QA-fynd. Procentsyntaktiska exempel `%` och `%20` granskades manuellt.
- QA-kontroll som kördes efter att translationerna redan hade lagts till rapporterade förväntade dubbletter för identiska källsträngar. De är inte kvalitetsfel i de nya strängarna.
