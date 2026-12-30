# Cacti – svensk uppföljning i Weblate

Vid första kontrollen rapporterade 32 komponenter 22 662 strängar och 165 poster med granskningsflaggor. live-checks.json är ögonblicksbilden före rättelserna. De flesta tekniska namn som är lika på båda språken kan behållas.

58 poster med felaktig betydelse, föråldrad text eller felaktiga platshållare rättades. submit.py kontrollerade att källtext, måltext och status var oförändrade före varje PATCH. Alla 58 lästes tillbaka med rätt måltext och status 20. receipts.json innehåller kvittenserna. Nyckeln hämtades från systemets nyckelring och sparades inte i underlaget.

Msgfmt passerade för rättelserna. L10n-lint rapporterade noll fel och tio skiljeteckenvarningar, främst frågor med punkt i engelskan. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd.

En ny fullständig hämtning misslyckades med HTTP 520 från tjänsten efter återläsningen. Det aktuella totalantalet varningar är därför obekräftat. Återstående poster i ögonblicksbilden behöver fortsatt bedömning.
