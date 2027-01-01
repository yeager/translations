# Luft – svenska inställningar

27 poster kontrollerades i Babblebirds officiella gränssnitt och lästes tillbaka via det publika API:t. Vid senaste återläsningen hade samtliga status translated och var inte inaktuella. Det innebär inte att de är formellt godkända eller införda i huvudgrenen.

Elva äldre texter uppdaterades mot ändrade källor. WireGuard-etiketten behölls. Övriga poster ingick i den tidigare genomgången av systeminställningarna. verification.json innehåller källtext, svensk text, fil och status vid återläsningen. verify.py kan upprepa läsningen. Ingen separat PR skapades.

## Språkkontroller

Svlang, hunspell-sv, l10n-lint, msgfmt, Swedish FOSS Terminology och svenska översättningsminnen kördes på urvalet. Källornas Fluent-inledningar har tagits bort i kontrollkopian. L10n-lint gav 0 fel och 3 varningar. Två gäller interpunktion och en gäller längd. De behöver bedömas i sammanhanget. Hunspell flaggade engelska ord inuti platshållare samt LocalSend. Kontrollerna bevisar inte semantisk riktighet eller godkännande i tjänsten.
