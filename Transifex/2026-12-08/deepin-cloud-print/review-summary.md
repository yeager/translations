# Deepin Cloud Print – svensk radgranskning

- API-inventering: 47 rader i två resurser; alla 47 svenska mål var tomma.
- Radgranskning och komplettering: 47/47 rader; alla 47 har nu svensk text i den lokala katalogen.
- Ändringar sparade i `deepin-cloud-print-reviewed.sv.po` och 47 kontextbevarande poster i `deepin-cloud-print-reviewed.sv.tmx`.
- Transifex-projektets API-status är `archived=true`. Ingen skrivning skickades; därför är de 47 översättningarna lokalt granskade men opublicerade och API:t har fortfarande 47 tomma strängar.
- Deepins projektsida säger att källkoden tillfälligt inte tillhandahålls eftersom detta är ett kommersiellt supportprojekt; Transifex anges som i18n-plats: https://www.deepin.org/en/original/deepin-cloud-print/.
- `msgfmt --check --check-format`: godkänd, 47 översättningar.
- `l10n-lint`: 0 fel, 0 varningar; en informationsnotis för den längre men tydligare översättningen av `Page punt`.
- `svlang skrivregler`: inga fynd. `svlang svengelska`: inga anglicismer.
- Hunspell-flaggar produkt-/företagsnamn och facktermerna `molnutskrift`, `molnutskriftsservern` och `molnskrivare`; dessa bedömdes i sammanhang och är korrekta sammansättningar.
- Terminologi och exact-match-förslag kontrollerades mot swedish-foss-terminology och swedish-tm; detaljer finns i `tm-term-matches.json`.

## Publiceringsstatus

Transifex API uppgav att projektet är arkiverat innan någon uppladdning. Inga strängar har markerats som granskade på servern och ingen API-skrivning har gjorts. Den lokala PO/TMX-kopian bevarar hela granskningen tills projektet kan återaktiveras.
