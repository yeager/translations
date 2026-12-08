# Mupen64Plus AE – svensk Transifex-granskning

- Omfattning: Market Listing (26 strängar) och Menu Strings (442 strängar), totalt 468.
- Kontrollerade: 1–400. Nya ändringar sparades för 399; raden `Custom profile` var redan granskad och slutgiltig och lämnades orörd.
- Transifex API: samtliga 400 måltexter lästes tillbaka exakt.
- L10n-lint: 0 fel. msgfmt godkände båda PO-utdragen. svlang hittade inga svengelska uttryck.
- Skrivreglerna flaggar `www` i två URL:er i marknadsbeskrivningen som falska positiva.
- Transifex nekar API-kontot att ändra granskningsflaggan (`403 permission_denied`). Översättningarna är sparade och kontrollerade; flaggan sattes inte.

Arbetet fortsätter från rad 401.
