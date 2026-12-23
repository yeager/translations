# Ushahidi Platform Client Mzima — svensk l10n-granskning

Datum: 2026-12-23

## Status

- Aktuell Transifex-resurs: 2 513 rader, 2 513 svenska översättningar, inga tomma mål.
- Fullständig radgranskning av alla 2 513 rader finns dokumenterad i backupen från 2026-12-20; den verifierades mot aktuell API-snapshot utan ändrade källsträngar.
- 49 översättningar hade ändrats sedan den tidigare granskningen. Alla ändrade rader granskades på nytt. 15 korrigeringar sparades i Transifex och lästes tillbaka från API:t. Övriga ändringar bedömdes och behölls.
- Kontot har översättarroll och alla API-rader har `reviewed=false`; den rollen kan inte sätta granskningsstatus.
- Releasekravet är uppfyllt: `v2026.41.0`, publicerad 2026-10-08.

## Korrigeringar

- `app.date_created`: `Skapandedatum` → `Skapad`
- `app.date_updated`: `Uppdateringsdatum` → `Uppdaterad`
- `activity.recent_activity_timeline`: `Tidslinje för den senaste aktiviteten` → `Tidslinje över senaste aktiviteter`
- `form.default_date_hint`: `Om inget datum anges används tidpunkten då inlägget skapades som standardvärde. Användaren kan fortfarande uppdatera {{ field_name }} efter att inlägget har skickats.` → `Om inget datum anges används tidpunkten då inlägget skapades som standard. Användaren kan fortfarande uppdatera {{ field_name }} efter att inlägget har skickats.`
- `survey.show_this_task_to`: `Visa uppgiften för alla när enkätsvaret publiceras` → `Visa uppgiften för alla när enkäten publiceras`
- `survey.collect_image_caption`: `Ta med ett fält för bildtext` → `Lägg till ett fält för bildtext`
- `survey.collect_media_caption`: `Ta med ett fält för bildtext` → `Lägg till ett fält för bildtext`
- `survey.targeted_survey.sample_question`: `Exempelfråga: Hej! Hur mår du i dag? Svara med egna ord.` → `Exempelfråga: Hej! Hur mår du i dag? Det kostar inget att svara.`
- `survey.targeted_survey.publish_notification_many`: `{{messages}} meddelanden skickas som en del av enkäten. Din teleoperatör debiterar dig för meddelandena.` → `{{messages}} meddelanden skickas som en del av enkäten. Din teleoperatör debiterar dig för meddelandena`
- `modal.donation.web_monetization_text`: `Ushahidi-installationer har nu stöd för intäktsgenerering på webben. Det är ett sätt att stödja webbplatser du tycker om utan annonsörer. Du behöver bara konfigurera webbläsaren. Klicka på länken nedan för att läsa om hur du kan donera.` → `Ushahidi-installationer har nu stöd för intäktsgenerering på webben. Det är ett sätt att stödja webbplatser du tycker om utan att behöva spela med i annonsörernas spel. Du behöver bara konfigurera webbläsaren. Klicka på länken nedan för att läsa om hur du kan donera.`
- `data_import.get_polling_info`: `Hämta information om statuskontroll` → `Hämta statusinformation`
- `data_import.import_explanation_required_fields`: `Alla obligatoriska enkätfält måste ha ett motsvarande värde i CSV-filen. Om exempelvis rubrikfältet är obligatoriskt måste det kopplas till en CSV-kolumn där varje rad innehåller ett värde.` → `Alla obligatoriska enkätfält måste ha ett motsvarande värde i CSV-filen. Om exempelvis rubrikfältet är obligatoriskt måste det kopplas till en CSV-kolumn där varje rad innehåller ett värde`
- `survey.who_can_contribute_to_task`: `Vem kan fylla i fälten i den här uppgiften?` → `Vem kan fylla i fälten i den här uppgiften`
- `notify.post.unfinished_post_task`: `Inlägget kan inte publiceras eftersom det har uppgifter som inte är slutförda.` → `Inlägget kan inte publiceras eftersom det har uppgifter som inte är slutförda`
- `settings.settings_list.user_settings_desc`: `Konfigurera API:et så att dina taggade Ushahidi-data kan laddas upp till ditt konto på Humanitarian Data Exchange (HDX).` → `Konfigurera API:et så att dina märkta Ushahidi-data kan laddas upp till ditt konto på Humanitarian Data Exchange (HDX).`

## Verktygskontroller

- `msgfmt --check`: godkänd.
- `l10n-lint` för ändrade strängar: inga fel; fyra versaliseringsvarningar gäller språkbenämningar som skrivs med liten bokstav på svenska.
- `svlang` konsekvenskontroll: inga avvikelser.
- `svlang` anglicismkontroll: inga träffar efter ändringen `taggade` → `märkta`.
- `svlang` skrivregler flaggar två blanksteg i PO-rader utan motsvarande dubbla mellanslag i visningstexten; bedömda som parserfalsklarm.
- `hunspell-sv`: körd på hela katalogen. Träffarna är till största delen produktnamn, API-termer och språk-/landsnamn; de har inte lagts till i ordlistan utan belägg.
- TMX innehåller alla 2 275 unika aktuella källtext/översättningspar. XML parsas korrekt och ingen live-parning saknas. Tidigare 56 TMX-enheter har ersatts eftersom alla motsvarande källtexter ingår i aktuell export.
