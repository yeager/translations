# Nextcloud Passman – radgranskning

## Underlag och tidigare täckning

- Transifex-projekt: `o:nextcloud:p:nextcloud`; resurs: `o:nextcloud:p:nextcloud:r:passman`.
- Releasevillkoret är uppfyllt: Passman 2.6.3, uppdaterad 2026-09-22 enligt [Nextcloud App Store](https://apps.nextcloud.com/apps/passman/releases?platform=9).
- Färsk API-inventering: 382 stabila käll-/översättnings-ID:n, alla med svensk måltext.
- Lokal historik och Nextcloud-TMX kontrollerades. Inga tidigare granskade ID:n för resursen `passman` hittades. Två Passman WebExtension-rader och nio Android-rader finns sedan tidigare, men de hör till andra resurser och räknas inte som täckning här.

## Batch 1

- 40/382 rader individuellt granskade mot källtext, occurrences, PHP-kommentarer och Passman-kontext.
- 11 måltexter korrigerade och samtliga 40 rader API-readback-verifierade.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar, 0 svlang-träffar och 0 platshållaravvikelser.
- 40 granskade former tillagda i Nextcloud-TMX. Transifex-kontot kan inte sätta `reviewed`-flaggan.
- Kvar i resursen: 342 rader. Fortsätt från rad 41.

## Batch 2

- Ytterligare 40/382 rader radgranskade (rad 41–80); 6 mål korrigerade och samtliga 40 API-readback-verifierade.
- Rättelserna tog bort en tredubblad sammansättningsdel, återställde singularformen för en inloggningsuppgift och ersatte felaktigt importerarterminologi med `importfunktion`.
- `msgfmt`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel; en varning är den avsiktliga slutpunkten efter en fullständig svensk mening. Svlang gav 0 träffar; Hunspell-träffarna är engelska platshållarnamn (`credential`, `line`, `num`, `rows`). Inga platshållaravvikelser.
- 40 former tillagda i Nextcloud-TMX. Färsk API-avstämning verifierar 80/80 granskade ID:n, källor och mål samt TMX-matchning utan avvikelser.
- Totalt: 80/382 rader, 17 korrigeringar. Kvar: 302 rader; fortsätt från rad 81.

## Batch 3

- Ytterligare 40/382 rader radgranskade (rad 81–120); 4 mål korrigerade och samtliga 40 API-readback-verifierade.
- Rättelserna återställde singularformen för en inloggningsuppgift och ersatte den tekniska knapplabeln ”Växla synlighet” med den tydliga funktionen ”Visa eller dölj”.
- `msgfmt`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel; en varning är den avsiktliga slutpunkten efter fullständig svensk mening. Svlang gav 0 träffar; inga Hunspell-träffar eller platshållaravvikelser.
- 40 former tillagda i Nextcloud-TMX. Färsk API-avstämning verifierar 120/120 granskade ID:n, källor och mål samt TMX-matchning utan avvikelser.
- Totalt: 120/382 rader, 21 korrigeringar. Kvar: 262 rader; fortsätt från rad 121.

## Batch 4

- Ytterligare 40/382 rader radgranskade (rad 121–160); 6 mål korrigerade och samtliga 40 API-readback-verifierade.
- Korrigeringarna förbättrade OTP-fält, instruktionen för generering vid skapande, teckenkravet i lösenordsgeneratorn, valvlösenordsetiketten och översättningen av total progress.
- `msgfmt`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar; informationsnotisen om `Year(s)` → `År` gäller att svensk singular och plural har samma form. svlang markerar bara domänförkortningen `OTP` som ovanlig; ingen anglicism eller skrivregelsavvikelse. Inga Hunspell-träffar eller platshållaravvikelser.
- 40 former tillagda i Nextcloud-TMX. Färsk API-avstämning verifierar 160/160 granskade ID:n, källor och mål samt TMX-matchning utan avvikelser.
- Totalt: 160/382 rader, 27 korrigeringar. Kvar: 222 rader; fortsätt från rad 161.

## Retroaktiv korrigering

Efter batch 4 korrigerades `No expiration date set`: `Inget utgångsdatum satt` → `Inget utgångsdatum har angetts`. Den tidigare formuleringen var onaturlig i sammanhanget. API-readback verifierades och Nextcloud-TMX skrevs över med den granskade måltexten.

## Batch 5

- Ytterligare 40/382 rader radgranskade (rad 161–200); 8 måltexter korrigerade och samtliga 40 readback-verifierade. Två slutmål finjusterades efter UI-kontextgranskning och verifierades på nytt.
- Rättelserna omfattar `Bookmarklet` → `Bokmärkeslänk`, importens inläsningsförlopp, lösenordsgranskningens genomsökning, delningsbehörigheterna och statusen för en väntande inbjudan.
- `msgfmt`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar; informationsnotisen om korta behörighetsrubriker löses genom `Läsa`/`Skriva`. Svlang gav 0 träffar; Hunspell-träffarna `password`, `scan` och `result` finns i bevarade platshållare. Inga platshållaravvikelser.
- 40 former tillagda i Nextcloud-TMX. Färsk API-avstämning verifierar samtliga 200 granskade ID:n, källor och slutmål samt TMX-matchning utan avvikelser.
- Totalt: 200/382 rader, 35 batchkorrigeringar samt 1 retroaktiv målfix. Kvar: 182 rader; fortsätt från rad 201.

## Batch 6

- Ytterligare 40/382 rader radgranskade (rad 201–240); 12 måltexter korrigerade och samtliga 40 API-readback-verifierade.
- Rättelserna täcker delningsdatum och knapphänvisning, lösenordsgissningarnas hastigheter, attacktyper, matchningsdetaljer och singularformen för credentials. Rate labels anger nu uttryckligen gissningar per tidsenhet; `10k` och `10B` har lokaliserats till `10 000` respektive `10 miljarder`.
- `msgfmt`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar; informationsnotisen om svenska citattecken är avsiktlig. Svlang-träffarna `l33t` och `versalvarianter` är en teknisk källterm respektive korrekt sammansättning; inga anglicismer eller skrivregelfel. Hunspell-träffarna är platshållare. Inga platshållaravvikelser.
- 40 former tillagda i Nextcloud-TMX. Färsk API-avstämning verifierar samtliga 240 granskade ID:n, källor och slutmål samt TMX-matchning utan avvikelser.
- Totalt: 240/382 rader, 47 batchkorrigeringar samt 1 retroaktiv målfix. Kvar: 142 rader; fortsätt från rad 241.


## Batch 7

- Ytterligare 40/382 rader radgranskade (rad 241–280); 5 måltexter korrigerade och samtliga 40 API-readback-verifierade.
- Rättelserna tog bort upprepade delar i `inloggningsuppgifter`, korrigerade `Share` från felaktiga `Resurs` till `Dela`, och gjorde tidsfiltret `Beginning` till `Hela tiden` enligt källkodens nyckel `alltime`. `Expiry time` rättades till idiomatiska `Förfallotid`.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar; informationsnotisen om `OTP` gäller den korta fältetiketten. svlang gav 0 anglicismer och skrivregelsfel; Hunspell-träffarna är platshållarnamn. Inga platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 280 granskade källor och slutmål; Nextcloud-TMX matchar också alla 280 former (inklusive den dokumenterade retroaktiva fixen).
- Totalt: 280/382 rader, 52 batchkorrigeringar samt 1 retroaktiv målfix. Kvar: 102 rader; fortsätt från rad 281.


## Batch 8

- Ytterligare 40/382 rader radgranskade (rad 281–320); 15 måltexter korrigerade och samtliga 40 API-readback-verifierade. Två texter finjusterades efter QA; samtliga slutmål lästes tillbaka igen.
- Rättelserna omfattar valvlistans etiketter, naturligare lösenordsinstruktioner, enhetsskrivning och svenska citattecken, konsekventa formuleringar för valvborttagning, borttagning av en dubblerad orddel samt filteretiketten `Starka`.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar, 0 svlang-anglicismer/skrivregelproblem och 0 platshållaravvikelser. Hunspell-träffarna är platshållarnamn.
- Färsk API-avstämning verifierar samtliga 320 granskade källor och slutmål; Nextcloud-TMX matchar också alla 320 former (inklusive den dokumenterade retroaktiva fixen).
- Totalt: 320/382 rader, 67 batchkorrigeringar samt 1 retroaktiv målfix. Kvar: 62 rader; fortsätt från rad 321.


## Batch 9

- Ytterligare 40/382 rader radgranskade (rad 321–360); 6 måltexter korrigerade och samtliga 40 API-readback-verifierade. En text finjusterades efter QA och lästes tillbaka igen.
- Rättelserna tog bort en fyrdubblad orddel, förbättrade notifieringar för delning och bearbetade Passmans informationsrika markdown-beskrivning med idiomatisk svenska och korrekt teknisk terminologi. Kontrollfunktionen för nya versioner fick en tydligare etikett.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar, 0 svlang-anglicismer/skrivregelproblem och 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 360 granskade källor och slutmål; Nextcloud-TMX matchar också alla 360 former (inklusive den dokumenterade retroaktiva fixen).
- Totalt: 360/382 rader, 73 batchkorrigeringar samt 1 retroaktiv målfix. Kvar: 22 rader; fortsätt från rad 361.


## Batch 10 och slutavstämning

- De sista 22/382 raderna (361–382) har radgranskats. 11 måltexter korrigerades; alla 22 verifierades via API-readback. Två texter finjusterades efter QA och lästes tillbaka igen.
- Rättelserna omfattar terminologi i kontoflytt och borttagningsbegäranden, en dubblerad orddel, tydligare statusmeddelanden och en korrekt stängningsåtgärd. En källrad med radbrytning/tabbar behåller exakt samma kontrolltecken i översättningen.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar, 0 svlang-anglicismer/skrivregelproblem och 0 platshållaravvikelser.
- Full avstämning: 382/382 live-ID:n och målformer har granskats. 0 tomma mål, saknade ID:n, käll-/målskillnader eller TMX-avvikelser. Samtliga 382 former finns i kanonisk Nextcloud-TMX. Två retroaktiva singularrättelser uppdaterades också i Transifex och TMX.
- Slutresultat: 382/382 rader, 84 batchkorrigeringar samt 2 retroaktiva korrigeringar. API:ts reviewerflaggor kunde inte ändras med behörigheten för denna token. Maskinläsbar slutavstämning: `passman-final-reconciliation.json`.
