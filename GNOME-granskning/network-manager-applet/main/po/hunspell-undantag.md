# Hunspell-undantag – NetworkManager main

Hunspell kördes med systemets svenska `sv_SE`-ordlista. Stavningskontrollen omfattade de svenska översättningarna; `translator-credits`, URL:er, formatplatshållare och kodvärden kontrollerades separat eller uteslöts från ordkontrollen. Ord som saknas i ordlistan granskades i sitt sammanhang. Inga bekräftade stavfel återstår.

## Godtagna undantag

- **Protokoll och standarder:** ARP, DHCP, EAP, IGMP, IPv4/IPv6, LACP, MACsec, MKA, MTU, PPPoE, SCTP, STP, VLAN, WPA, WireGuard och närliggande protokollbeteckningar.
- **Tekniska värden och kodidentifierare:** `AllowedIPs`, `base64`, `firewalld`, `fwmark`, `genpsk`, `nm-applet`, `nm-connection-editor`, `pubkey`, `usetempaddr`, `wg`, `wlan`, `.cer`, `.crt`, `.der`, `.key`, `.p12`, `.pem` samt exempel som `em1`.
- **Produkt- och API-namn:** NetworkManager, GObject och produktens egna gränssnittsnamn.
- **Svenska fackord och sammansättningar som ordlistan saknar:** bland annat `adressgenereringsläge`, `anslutningsassociationsnyckel`, `halvduplex`, `IGMP-snooping`, `prioritetspausöverföring`, `sändarlastbalansering`, `datacenterbryggning`, `punkt-till-punkt-kryptering` och `uppfördröjning`.
- **Acceleratormarkeringar:** enskilda `_` i GTK-strängar är formateringsmarkörer, inte bokstäver. Markörerna har kontrollerats separat; inga acceleratorer använder å, ä eller ö.

Råa resultat finns i `hunspell-unrecognized.txt` och `hunspell-contexts.txt` för reproducerbar kontroll.
