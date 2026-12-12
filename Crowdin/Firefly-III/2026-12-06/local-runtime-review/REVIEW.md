# Firefly III – lokal svensk språkgranskning

Datum: 2026-12-06 · Firefly III 6.7.9 · locale `sv_SE`.

Granskningen gjordes efter att Firefly III installerats lokalt och startsidan visat flera språkfel. De här ändringarna ligger i den lokala installationen och har inte skickats till Crowdin.

## Ändringar

- Rättade startsidans rubriker: `Home` och det felaktiga `Vad spelas?` blev `Startsida` och `Välkommen tillbaka!`.
- Rättade den sammansatta kontosträngen till `Sparkonto på :bank_name`.
- Förbättrade svenska i startguiden och startsidans diagramtexter; rättade bland annat särskrivningar, böjning och formuleringen `Oroa dig in`.
- Översatte synliga kvarvarande texter, bland annat `Exchange rates` och `Subscriptions`.
- Tog bort `vänligen` i uppmaningar där en direkt formulering fungerar bättre och rättade stavning/grammatik i flera felmeddelanden.

PHP-syntax kontrollerades för de ändrade språkfilerna. De fullständiga lokala språkfilerna finns i `swedish/`.

## Inskick till Crowdin

- Skickade 37 nya svenska översättningsförslag via Crowdin Cloud API för 37 rättade strängar. Sex förslag fanns redan och skickades inte igen.
- Crowdin API bekräftade varje inskick och alla 37 förslag verifierades därefter genom en ny API-avläsning. Förslagen är inte auto-godkända.
- Exakt innehåll och Crowdin-ID:n finns i `crowdin-submitted-translations.json`; API-verifiering finns i `crowdin-submission.json`.
