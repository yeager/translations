# Canaille Documentation – svensk översättning (pågående)

Kontrollerad 2026-12-22. Projektets aktuella release är 0.4.5 från 2026-11-19. `documentation` är en olåst PO-komponent på `main`. Projektinstruktionen säger att endast kompletta översättningar ska sammanfogas.

## Status

- Weblate före arbetet: 46/2 849 översatta, 0 fuzzy, 0 felande kontroller.
- Lokalt efter batch 01: 96/2 849 översatta, 0 fuzzy; 50 nya strängar har granskats och 1 av de 46 befintliga översättningarna har rättats (`Policy URI` → `URI till integritetspolicy`).
- Serverfilen är inte uppdaterad: ofullständiga översättningar skickas inte in.
- 2 753 strängar återstår lokalt. Alla källrader behålls i `remaining-entries.json`.

## Batch 01

Batchen täcker de första 50 tomma posterna i versionshistoriken. Den bevarar RST-länkar, roller, kodvärden, RFC-/issue-referenser, URL:er och tekniska versioner.

- `msgfmt --check --check-format`: godkänd.
- `l10n-lint` utan `--gtk`, med referens-POT och Canaille-ordlista: 0 fel och 0 varningar bland översatta rader (2 informativa gränstecken-notiser när svensk text börjar före en RST-roll/kodmarkering).
- Jämförelse av platshållare, RST-markup, URL:er, radbrytningar och understreck: 0 avvikelser i 96 fyllda strängar.
- Stavningskontroll körd med `hunspell -d sv_SE`; okända tekniska termer och sammansättningar listas i `hunspell-progress-unknown.txt` för fortsatt manuell genomgång.

## Filer

`doc.pot` och `sv-before.po` är dagens fullständiga originalnedladdningar. `sv-working.po` innehåller arbetet hittills. `batch-01-reviewed.json`, `structural-progress.json`, `l10n-batch-01.json`, `preflight.json` och `release-status.json` dokumenterar urval och kontroller.

## Blockerare

Inga externa blockerare. Komponenten är ofärdig lokalt; uppladdning väntar tills samtliga 2 803 tomma strängar är översatta och hela filen har validerats.
