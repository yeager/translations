# Music Assistant – komplettering av svenska Lokalise-strängar (2026-12-18)

Två nya oöversatta svenska mål hittades i liveinventeringen: en frontend-inställningsbeskrivning och ett Music Quiz-felmeddelande i servern. Källtexterna och sammanhangen verifierades mot aktuell frontend- och serverkod.

## Översättningar

- `auth::profile_pages::dashboards_description`: “Vad som visas på varje skärm du castar till”. Texten beskriver dashboard-innehåll på skärmar som tar emot MA-castning.
- `provider.music_quiz.errors.music_quiz_sources_not_shared`: “Ingen av den valda musiken finns på en musikkälla som delas med alla användare, även gäster.” Serverkoden kopplar felet till musikquizets innehållskällor vars åtkomst inte omfattar quizdeltagarna.

## Kontroll och inlämning

- Före skrivning verifierades respektive nyckel-ID, svenska översättnings-ID, tom svensk måltext och exakt engelskt segment genom Lokalise API.
- Båda texterna skickades till befintliga Lokalise-översättnings-ID:n och lästes tillbaka. Text, nyckel, `sv_SE` och `is_untranslated=0` stämde.
- Båda posterna markerades som **Verified** i Lokalise-webbappen. API-läsningen efteråt bekräftar `is_unverified=false`, `is_fuzzy=false` och `is_untranslated=0` för båda. Den separata `is_reviewed`-flaggan är fortfarande `false`; användarens Lokalise-roll har `review=0` och kan inte sätta den flaggan. De verifierade översättningarna finns däremot nu registrerade som Verified i Lokalise.
- Efterkontrollen hittade inga tomma aktiva svenska mål i frontend, mobilapp, server eller desktop: 3 423, 774, 3 392 respektive 182 nycklar inventerades.
- `l10n-lint --language sv --terminology`: 0 fel och 0 varningar. `msgfmt --check`, `svlang svengelska`, `svlang skrivregler --enable-interpunktion` och `svlang consistency` passerade. `svlang natural` gav 10/10.
- Hunspell flaggade `castar`; ordet granskades manuellt som precis svensk böjning av tekniska verbet `casta`.
- Kanonisk MA-TM kontrollerades; ingen exakt källtextträff fanns för de två nya strängarna.

## Källrevisioner

- MA frontend: `25702147421ffc53db423173889d7df0ad74cd1a`
- MA server: `2a1cd21adb375c980206e879523b2a8bcb23b9fd`

API-kvittona innehåller inga användaridentiteter eller autentiseringsuppgifter. `live-status-after.json` redovisar befintliga Lokalise-statusflaggor efter uppdateringen.


## Ny livekontroll (2026-12-18)

Lokalises inbyggda filter för oöversatta poster visade **Nothing found** i MA Frontend, Server, Mobile App och Desktop App. Kontrollens projektreferenser och källrevisionerna för Frontend/Server finns i `live-untranslated-filter-check.json`. Det verifierar bara att filtret inte hittade tomma svenska mål vid kontrolltillfället; det är ingen gransknings- eller releaseattest.
