# Kontext — game.libretro.fbneo

Katalogen är Kodi-tillägget för FinalBurn Neo, en emulator för arkadspel. Källkoden `game.libretro.fbneo/resources/settings.xml` kopplar sträng-ID:n till grupper för allmänna inställningar, video, ljud, inmatning, Neo-Geo och bildrutehoppning. `#30007`–`#30016` är knappkombinationer till servicemenyn; knappnamnen är tekniska kontrollvärden. `#30076`–`#30107` är numrerade felsöknings-DIP-switchar. `#30111`–`#30117` beskriver hur många bildrutor som hoppas över.

XML-filen innehåller även alternativvärden utan lokaliserade label-ID:n, bland annat `hide with lightgun device`, `always hide` och `always show`. De är strängvärden för inställningen och ingår inte i PO-katalogen; de har därför bevarats som tekniska värden.

Källversion i `addon.xml.in`: `1.0.0.114`. GitHub API saknar en publicerad Release för repot; senaste commit är 2026-12-18 (`485d1c3e38c27be4ac0a05222b72b94222b04bf8`). Det visar aktuell aktivitet. Kodi-projektets översättningsgranskning är aktiverad.
