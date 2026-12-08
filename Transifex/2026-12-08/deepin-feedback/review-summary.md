# Deepin Feedback – svensk radgranskning

- Alla 203 API-rader i de två resurserna har granskats. 181 rader innehåller användartext; 22 är JSON-struktur som ska lämnas orörd.
- Av de 181 strängarna rättas 24 befintliga svenska översättningar och 135 tidigare tomma mål får svensk text. Ytterligare 17 befintliga mål behålls och fem tomma mål behålls som officiella produktnamn eller etablerade svenska etiketter.
- Produkttermer kontrollerades mot swedish-tm och Swedish FOSS Terminology. `Deepin Desktop Environment` korrigeras från `Deepin Operativsystem` till `Deepin-skrivbordsmiljö`; övriga Deepin-termer följer tillgängliga granskade TM-poster där sådana finns. `Bugzilla` behålls som produktnamn.
- Transifex API bekräftar `archived=true`. Den aktuella API-avläsningen visar 46 rader i `deepin-feedbackpot` (41 översatta, 2 markerade som granskade) och 157 i `english_jsontxt` (alla tomma). Ingen skrivning gjordes; lokala PO/TMX-förslag är opublicerade.
- `msgfmt --check --check-format`: godkänd för fullkatalogen och den fokuserade katalogen. `l10n-lint --terminology`: 0 fel och 0 varningar (181 användarsträngar; fullkatalog 203 rader).
- `svlang` naturlighetskontroll, en sträng i taget: medelpoäng 10/10; ingen sträng under 7. Hunspell-SV kontrollerades; återstående träffar efter sanering är produktnamn och kodformat/platshållare, inte saknade svenska ord.
- `deepin-feedback-reviewed.sv.po`, `review-proposal.json`, `proposal.txt`, API-avläsning, QA-utdata och `deepin-feedback-reviewed.sv.tmx` sparas lokalt och säkerhetskopieras i `yeager/translations`. TMX-posten uppdaterar också den felaktiga Deepin-termen i svensk Transifex-TM.
