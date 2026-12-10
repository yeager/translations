# Nextcloud Dialogs Library – svensk radgranskning

Granskat 2026-12-10 via Transifex API: resurs `o:nextcloud:p:nextcloud-dialogs-library:r:fa107957a0e72c548e43c2b61dd47ab4`, språk `sv`. Källkod och upstreamkatalog kontrollerades mot projektets `lib/components/PublicAuthPrompt.vue`, `lib/composables/filesSettings.ts` och svenska `l10n/sv.pot`.

- 81 av 81 aktuella rader radgranskade; inga tomma mål.
- Fem mål förbättrades och samtliga fem lästes tillbaka från Transifex API. Ändringarna gäller knapptexten för att spara ett gästnamn, statusprefixet `Success`, en feltext om sorteringsvyerna i appen Filer samt två varningar om överskrivning.
- Två pluralrader bevarades; 83 singular-/pluralformer och platshållare kontrollerades.
- TMX innehåller 81 unika resurs-ID:n och status `manually-reviewed`.
- Reviewer-flaggor ändrades inte; teamrollen är översättare.
- QA: `msgfmt --check` godkänd; `l10n-lint` 0 fel/0 varningar; `svlang` inga anglicismer eller skrivregelfel; lokala `hunspell-sv` flaggar endast mallplatshållarna `dirname`, `message`, `nickname`, `nodename` och `target`.
- Termbankens kanoniska termer för *folder*, *folder name*, *overwrite*, *success* och *file view* kontrollerades. `mappnamn` finns redan i hunspell-sv. Vyfeltexten använder kontextformen “vyerna för Filer”, eftersom koden avser sorteringsvyerna i Files-appen, inte enskilda filvyer.

`review.json`, `changes.json`, `readback.json`, `reviewed.sv.po`, `live.json`, TMX och QA-filerna bevarar granskningen.
