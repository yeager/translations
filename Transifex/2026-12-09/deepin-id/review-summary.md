# Deepin ID — svensk radgranskning

- 174/174 rader granskade: 130 backend och 44 frontend.
- 103 översättningar rättade. Två allvarliga fel rättades: lösenordslängden `8–24` blev `8–64` och felmeddelandet om användarnamn slutade felaktigt med att lösenord skulle anges. Veckodagen `Sun` rättades från `Sol` till `Sön`.
- Projektet har `archived=true` i Transifex. Inga API-ändringar skickades; alla förslag är lokalt granskade och opublicerade.
- `msgfmt --check --check-format`: godkänt för båda PO-filerna. l10n-lint: 0 fel, 55 varningar. Varningarna är främst meningsslut som följer svensk meningsinterpunktion trots att källan saknar punkt, tre avsiktligt borttagna källblanksteg och en genvägsvarning på intervalltext. `Wuhan Deepin Technology Co., Ltd.` behölls som juridiskt namn.
- svlang: 0 svengelska träffar och 0 skrivregelfel. Hunspell flaggar bara egennamn/förkortningar och datumformatet; inga ord lades till.
- Fullständiga API-ögonblicksbilder, radbeslut, PO och TMX finns i katalogen.
