# Hunspell-SV: batch 11

Kontroll körd med systemets `sv_SE`-ordlista via `hunspell -d sv_SE -l` på de 42 ändrade målsträngarna. Fem unika markeringar granskades manuellt; ingen är ett stavfel.

- `GitLab` — produktnamn.
- `LDAP-servern`, `LDAPv3` — protokoll- och serverterminologi.
- `WebKitWebProcess` — teknisk processidentifierare från källkoden.
- `snabbmeddelandeadresser` — korrekt svensk sammansättning för adresser i kontaktens snabbmeddelandesektion.

`hunspell-sv` finns inte som separat körbart kommando i miljön. Den installerade Hunspell-motorn och svenska `sv_SE`-ordlistan användes direkt.
