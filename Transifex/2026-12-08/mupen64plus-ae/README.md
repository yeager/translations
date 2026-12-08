# Mupen64Plus AE – svensk Transifex-granskning

- Omfattning: Market Listing (26 strängar) och Menu Strings (442 strängar), totalt 468.
- Radgranskade och uppladdade: 1–160 (160 strängar).
- Transifex API: samtliga 160 måltexter lästes tillbaka exakt.
- L10n-lint: 0 fel för båda resurserna. msgfmt godkände båda PO-utdragen. svlang hittade inga svengelska uttryck.
- Skrivreglerna flaggar `www` i två URL:er i marknadsbeskrivningen som falska positiva.
- Hunspell markerar produktnamn och tekniska termer, samt `haptisk`, som finns i grundordlistan men inte i den utökade ordboksfilen som användes för kontrollen.
- Transifex nekar API-kontot att ändra granskningsflaggan (`403 permission_denied`). Översättningarna är sparade och kontrollerade; flaggan sattes inte.

Arbetet fortsätter från rad 161.
