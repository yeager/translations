# HandBrake Windows UI — svensk radgranskning

Datum: 2026-12-09

- Granskade samtliga 1 104 aktuella strängar i resurserna `Resources.resx` (1 013) och `ResourcesTooltips.resx` (91).
- Rättade 469 unika poster i batchgranskningen; därefter gjordes ytterligare verifierade formatterings- och konsekvensrättningar.
- Alla ändringar skickades till Transifex API och lästes tillbaka. Granskar-/korrekturläsarflaggor ändrades inte; kontot har översättarroll.
- Validering: `msgfmt --check` godkänd, TMX XML godkänd, `l10n-lint`: 0 fel och 25 varningar. Varningarna är huvudsakligen kontext-/interpunktionsträffar i tekniska strängar.
- `svlang` naturlighetspoäng: 6,1/10; flera flaggor orsakas av platshållare, tekniska termer och korta UI-etiketter.
- Hunspell-träffar granskades som signaler; de flesta är codec-namn, parameternamn, förinställningar eller tekniska värden.

Filerna `reviewed.sv.po` och `sv-transifex-handbrake-win-ui.tmx` är genererade från senaste Transifex API-läsningen.
