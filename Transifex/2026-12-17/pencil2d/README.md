# Pencil2D: svensk radgranskning

Datum: 2026-12-17. Transifex-projekt: `o:pencil2d:p:pencil2d`.

## Omfattning och resultat

Alla fyra resurser radgranskades: desktop-entry (4), mui_po (3), installeraren (62) och huvudresursen pencil-ts-master (1333), sammanlagt 1402/1402. Inga svenska måltexter är tomma. 377 unika översättningar ändrades jämfört med den tidigare fullständiga snapshoten. Varje ändring kontrollerades genom Transifex API och lästes tillbaka; en ny fullständig livehämtning bekräftar alla 1402 aktuella poster.

Alla 33 äldre TMX-poster stämdes av mot live-resursen. Samtliga ingår i den nya kanoniska filen; 18 föråldrade TM-värden ersattes av de granskade aktuella texterna.

## QA

- `msgfmt --check --check-format`: godkänd, 1402 översatta meddelanden.
- `l10n-lint`: 0 fel, 5 varningar. Samtliga fem gäller kolon mitt i källtexten som tagits bort i naturliga svenska omskrivningar. Kontroll av avslutande skiljetecken: 0 avvikelser.
- `svlang skrivregler --enable-interpunktion`: inga träffar efter hantering av markup och avsiktliga mellanslag kring enheter.
- `svlang svengelska`: inga anglicismer.
- Hunspell-sv: 100 flaggade ordformer manuellt genomgångna; se [hunspell-review.md](hunspell-review.md).
- Platsmarkörer, HTML-taggar och radbrytningar: 0 strukturella avvikelser.
- Swedish FOSS Terminology och befintlig Pencil2D-TM användes för termkontroll och för att undvika dubbelarbete.

## Begränsning i Transifex

API-kontot saknar granskarbehörighet. Transifex returnerade `403 permission_denied` när granskningsflaggan skulle sättas. Översättningarna sparades ändå och verifierades; granskningsflaggan lämnades orörd.

## Filer

- `current-rows.json`: fullständig live-snapshot efter API-uppdateringarna.
- `reviewed-rows.json`: alla granskade käll- och måltexter.
- `changes.json`: ändringar mot föregående fullständiga snapshot med API-återläsning.
- `pencil2d.sv.po`: QA-katalog.
- `sv-transifex-pencil2d.tmx`: kanonisk TMX med 1402 unika enheter.
- `prior-tm-reconciliation.json`: avstämning mot äldre TMX-filer.
