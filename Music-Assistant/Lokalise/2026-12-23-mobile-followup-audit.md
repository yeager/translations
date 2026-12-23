# Music Assistant Mobile – uppföljande svensk Lokalise-granskning

## Lägg till i en spellista

- Granskade `action_add_to_playlist` (key ID `857351105`, translation ID `10318685260`) och `playlist_add_to_title` (key ID `857351148`, translation ID `10318685303`) mot aktuell MA Mobile-källkod, commit `999195c874b9f09c54eccb32f10d910702fe326d`.
- Båda engelska strängarna är `Add to playlist`. `ItemAction.kt` och `CollapsibleQueue.kt` använder åtgärdstexten; `AddToPlaylistDialog.kt` visar den andra strängen som rubrik över väljardialogen. Den svenska måltexten `Lägg till i spellista` saknade artikel och lät ofullständig. Uppdaterade båda till `Lägg till i en spellista`, vilket tydligt beskriver att användaren väljer en spellista.
- `swedish-tm` har äldre motsvarigheter med både `Lägg till i spellista` och `Lägg till i spellistan`; ingen är exakt facit för dialogkontexten. FOSS-termbanken stöder `spellista` som term.
- Lokalise precondition-GET kontrollerade båda key IDs, translation IDs, `sv_SE`, tidigare mål och `is_unverified=false`. PUT följdes av GET-readback för båda; exakt nya mål bekräftades med `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. Full aktuell sv_SE `strings.xml`-lint: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## Anslutningsstatus och beskrivning av egen drift

- Granskade `reconnect_dialog_message` (key ID `958011195`, translation ID `10318685682`) mot `ConnectionStatusOverlay.kt`. Rättade kommaskarven till `Anslutningen till servern har brutits. Försöker återansluta`.
- Granskade `settings_about_description` (key ID `857351227`, translation ID `10318685382`). Ersatte det vaga `drivs på egen server` med `som du kör på din egen server`, samma klara formulering som redan används i MA Mobiles nyare `settings_about_music_assistant_description`.
- Lokalise precondition-GET kontrollerade båda aktuella nycklarna, språk `sv_SE`, tidigare mål och `is_unverified=false`. PUT följdes av GET-readback som bekräftade exakta nya mål och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.
