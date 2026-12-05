# Bijiben Help — svenska, `master`

- Damned Lies: <https://l10n.gnome.org/vertimus/bijiben/master/help/sv/>.
- Upload: 2026-12-05, kommentaren **”Granskad och klar”**, åtgärd `1584071`.
- Upstream-gren: `master`; källkodens commit: `5ce518146f2b371d31c886d42f4166c30abe4d45`.
- POT: skapad 2026-12-01 07:45 UTC; SHA-256 `2ea532693d03f9d2f81027979cb547522117d19b9fd673c3f5c9b78f623e9b76`.

## Granskning

Alla 122 aktiva poster radgranskades mot aktuell POT och källkoden. Före granskningen var katalogen 122/0/0 (översatta/fuzzy/oöversatta); efter granskning är den fortsatt 122/0/0. Jag rättade 46 befintliga översättningar och lade inte till några nya. Bland rättelserna finns ”kastade anteckningar” → ”anteckningar från papperskorgen”, ”sorterade/osorterade listor” → ”numrerade listor/punktlistor”, idiomatisk svensk instruktionstext och formuleringar om anteckningsböcker och e-post.

`Last-Translator` är uppdaterat till Daniel Nylander <gnome@danielnylander.se>.

## Validering

- `msgcmp` mot aktuell POT: godkänd; källnycklarna matchar.
- `msgfmt --check --check-format --statistics`: godkänd, 122 översatta meddelanden.
- `l10n-lint --language sv` (utan `--gtk`): 0 fel, 1 varning. Varningen gäller den tekniska bildreferensen `notes-3-36.png`; filnamn och MD5 har verifierats mot källan och är oförändrade.
- Egen kontroll av PO-nycklar, markup, platshållare, acceleratorer och hårda radbrytningar: 0 avvikelser.
- Hunspell-SV (`hunspell -d sv_SE`) på ändrade texter: inga okända ord.
- Alla 16 Mallard/XML-filer parsades. Tre externa bildreferenser finns och deras MD5-värden matchar upstream.
- Uppladdad PO och sammanslagen PO för åtgärd `1584071` har vardera 122 aktiva poster och matchar den granskade PO-filen exakt. API:t visar `Translated`, 122/0/0.

## GNOME-TM

Kontrollerades 107 unika, användarsynliga käll-/målpar. 98 par saknades i `sv-gnome.tmx` och lades till; 9 fanns redan. Inga granskade par saknas efter uppdateringen. TMX är XML-validerad; Gitleaks skannade 477 777 444 byte och hittade inga hemligheter. TMX pushad till `yeager/swedish-tm/main` (`1e739066a73b33cb22969511547c0fe5e19eb6e4`). Se [TM-uppdateringsrapporten](tm-update.json) och [GNOME-TM-täckningsrapporten](../../../GNOME-TM-coverage-2026-12-05.json).

## Arkivfiler

- [Original-POT](bijiben-help.master.pot)
- [Original svensk PO före granskning](bijiben-help.master.sv.original.po)
- [Granskad svensk PO](bijiben-help.master.sv.reviewed.po)
- [Unified diff](bijiben-help.master.sv.review.diff)
- [Inskickad fil från åtgärd 1584071](submitted-action-1584071.po)
- [Sammanslagen fil från åtgärd 1584071](merged-action-1584071.po)
- [Damned Lies-aktivitetssida sparad efter uppladdning](activity-after-upload.html)
- [Valideringsresultat](validation.json)
- [TM-uppdateringsrapport](tm-update.json)
- [Gitleaks-resultat för GNOME-TM](gitleaks-tm.json)
