# Mupen64Plus AE – svensk Transifex-granskning

- Omfattning: Market Listing (26 strängar) och Menu Strings (442 strängar), totalt 468.
- Radgranskade: 468 av 468. Två strängar var redan granskade och slutgiltiga; de lämnades orörda.
- Transifex API: samtliga 468 måltexter lästes tillbaka exakt.
- Formatkontroller: platshållare, bokstavliga `\n`-sekvenser och HTML-taggar matchar källan.
- L10n-lint: 0 fel. `msgfmt --check`: godkänt. svlang hittade inga svengelska uttryck.
- svlang markerar `www` i två URL:er och den bokstavliga koden `????` som skrivregelfel; båda är avsiktliga källvärden.
- Hunspell-flaggarna gäller främst produktnamn, kodidentifierare, filändelser och tekniska sammansättningar.
- Transifex nekar API-kontot att sätta granskningsflaggan (`403 permission_denied`). Själva texterna sparades och verifierades.

Katalogen är klar. Fortsätt med ett annat aktivt Transifex-projekt; QGIS-dokumentationen och Cataclysm-DDA är pausade.
