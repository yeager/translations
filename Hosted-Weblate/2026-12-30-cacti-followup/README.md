# Cacti – fortsatt svensk granskning

17 föreslagna rättelser efter genomgång av de återstående olika måltexterna i ögonblicksbilden live-checks.json. Rättningarna gäller bland annat felaktiga fältnamn, borttappad betydelse och otydliga formuleringar. Oförändrade tekniska namn kan vara korrekta.

msgfmt och l10n-lint passerade utan fel eller varningar. Svlang och Hunspell flaggade främst produktnamn och facktermer. FOSS-termbanken gav 16 träffar för bedömning. Ingen exakt källtextmatch hittades i de 15 installerade svenska TMX-minnena. Kontrollerna ersätter inte bedömning i källkodens sammanhang.

Weblates API svarade HTTP 520 vid kontrollen. Dessa 17 rättelser har därför inte skickats in. submit.py kontrollerar källtext, måltext och status mot ögonblicksbilden före varje ändring och läser tillbaka resultatet. Skriptet hämtar behörigheten från systemets nyckelring via cacti-sv/credential.py. Ingen token ingår i arkivet.
