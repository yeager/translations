# authentik — svensk Transifex-granskning (pågår)

Officiellt projekt `goauthentik/authentik`; Transifex project `o:authentik:p:authentik`; locale `sv_SE`. Officiella projektutgåvor har publicerats under december 2026, så projektet ryms inom 24-månadersgränsen.

## API-inventering och komplettering

API-inventeringen omfattar 1 412 Backend-rader och 3 648 Frontend-rader (5 060 totalt). Tre saknade mål har översatts. Ytterligare 15 befintliga översättningar har korrigerats efter radgranskning. Alla 18 ändringar har skickats via Transifex API och lästs tillbaka med exakt måltext. Inga tomma mål återstår i inventeringen efter skrivningarna.

## Granskningsstatus

Detta är en pågående arbetskopia, inte en färdig radgranskning. De 5 060 raderna ska fortfarande granskas språkligt rad för rad. `current-rows.json` är aktuell API-data för id, källtext, måltext och granskningsflagga. Transifex-kontot har rollen `translator`, så granskningsflaggorna förblir avstängda.

`l10n-lint.json`, `svlang-*`, `hunspell-unknown.txt` och `termbank-exact-hits.json` innehåller maskinella granskningsunderlag. Lint-rapporten täcker 4 636 poster från lokala kataloger från november 2026; den är därför endast stöd och måste ersättas med en körning på färska API-kataloger innan den används som status för ändringarna.

Batch 001: 15 befintliga poster radgranskades, ändrades och verifierades individuellt mot API:t. Detaljer och readback finns i `reviewed-batch-001.json` och `reviewed-batch-001-readback.json`.
