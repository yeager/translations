# ownCloud Web App Store – svensk granskning

Granskade de 34 nya raderna i `app-store`; de 19 redan befintliga raderna lämnades orörda. De nya målen skickades via Transifex API och lästes tillbaka. Resursen är nu 53/53 översatt.

Terminologin för *extension* följer den befintliga ownCloud TM: ”tillägg”. QA: l10n-lint 0 fel/varningar; svlang 10/10, inga anglicismer eller skrivregelfel; Hunspell flaggade bara produktnamnet oCIS och platshållaren `name`; msgfmt godkände katalogen.

API-läsning och radmanifest finns här. En enda projekt-TMX uppdaterades: `sv-owncloud.tmx` i `yeager/swedish-tm`.
