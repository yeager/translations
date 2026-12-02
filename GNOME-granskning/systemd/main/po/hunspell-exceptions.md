# Hunspell-SV-undantag — systemd main/po

Kontrollerat med `hunspell -d sv_SE -l`. Hunspell flaggade 26 ordtoken, samtliga protokollnamn eller tekniska termer/sammansättningar; inga vanliga svenska ord behöver undantas.

- `DHCP`, `DNSSEC`, `LLMNR`, `NTP`, `RTC`, `TLS`, `UTC`: standardiserade protokoll- och klockförkortningar.
- `FORCERENEW`: DHCP-meddelandet enligt RFC 3203.
- `systemd-networkd`: produkt-/komponentnamn.
- `multicast-DNS`, `NTP-servrar`, `NTP-inställningar`, `DHCP-servern`, `FORCERENEW-meddelande`: tekniska sammansättningar med protokollnamn.
- `tillitsankare`: svensk fackterm i DNSSEC; här i uttrycket *negativa tillitsankare*.

Vissa tokens förekommer både med och utan avslutande skiljetecken i Hunspell-utdata.
