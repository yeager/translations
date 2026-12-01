# NetworkManager-libreswan — main/po (sv)

- Aktivitet: <https://l10n.gnome.org/vertimus/networkmanager-libreswan/main/po/sv/>
- Aktuell POT hämtad på nytt via Damned Lies API 2026-12-01: 119 aktiva strängar; `msgcmp` bekräftar att granskningen matchar.
- API före uppladdning: 119 översatta, 0 fuzzy, 0 oöversatta. Ingen tidigare uppladdning finns på aktivitetssidan; ReserveForTranslation och UploadTranslation är tillgängliga.
- Nya översättningar: 0
- Rättade befintliga översättningar: 14 (den äldre noteringen angav felaktigt 12).

Hela katalogen är radgranskad. VPN-beskrivningarna och terminologin är granskade; `plugin` är översatt som `insticksmodul`. Två befintliga livslängdsmeddelanden hade stavfelen ”ekunder”, ”inuter” och ”agar”; de är rättade till ”sekunder”, ”minuter” och ”dagar”. Den återstående användarsynliga etiketten `config:` är ändrad till `konfig:`. Tekniska konfigurationsnycklar, protokoll, algoritmer, värden och metavariabler är bevarade eller översatta där de är beskrivande: exempelvis `ike <förslag>`, `dpdtimeout <tidsgräns>` och `ipsec-interface ... <tal>`.

`Last-Translator` är Daniel Nylander <gnome@danielnylander.se>. `msgfmt --check --check-format`, `msgcmp` och `l10n-lint --language sv` passerar utan fel eller varningar. l10n-lint visar informationsnotiser för skillnader i skiljetecken och svenska acceleratorpositioner. Egen kontroll av printf-platshållare, antal metavariabler, radbrytningar och acceleratorer passerar; inga acceleratorer använder `ä`, `å` eller `ö`.

`hunspell -d sv_SE -l` kördes på ändrade texter. Efter rättelserna flaggar den bara tekniska identifierare, enumvärden, algoritmer/protokoll och korrekta sammansättningar, till exempel `IPsec`, `RSA`, `ECDSA`, `SHA2`, `RSASSA-PSS`, `ike`, `dpddelay`, `NSS`, `Libreswan`, `yes/no`, `redigeringsinsticksmodulen` och `säkerhetsgatewayerna`.

Katalogen är komplett och står i inskickningskö; den skickas när intervallet på minst tio minuter sedan föregående uppladdning har passerat.

- Inskickad fil: `networkmanager-libreswan.main.sv.merged-2026-12-01.po` (119 aktiva poster; identisk med granskad fil).
