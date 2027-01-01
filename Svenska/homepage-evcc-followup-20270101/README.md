# Homepage – svensk uppföljning

Dev vid 8e5e8de0a5ee5942abf9ef3125ad2a91d59d4a6f kontrollerades mot GitHub. Fyra evcc-etiketter förtydligades eftersom widgeten visar effekt i kW. Ändringarna finns i context-changes.json. Hela katalogen finns i sv-common.json.

## Kontroll
- verify.py verifierade 817 ändringar mot basen och samtliga 967 nycklar.
- Msgfmt och l10n-lint passerade. Lint rapporterade 0 fel och 0 varningar.
- Svlang, hunspell-sv, swedish-foss-terminology och swedish-tm kördes som stöd för språkgranskning. Term- och stavningsförslag kräver kontextuell bedömning.
- i18next verifierade 967 resurser. Tre evcc-widgettester passerade.
- Fullständig visuell kontroll återstår.

## Inlämning
Ingen PR eller Crowdin-uppladdning gjordes. Projektets CONTRIBUTING.md kräver att en människa personligen granskar, verifierar och skickar bidrag och avvisar huvudsakligen AI-genererade bidrag. Det arkiverade arbetsutkastet är AI-assisterat.
