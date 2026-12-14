import json, pathlib, re, time, urllib.request, urllib.error
from collections import Counter
from datetime import date
OUT=pathlib.Path(__file__).parent
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com'; HEADERS={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
RESOURCE='o:nextcloud:p:nextcloud:r:android-notes'
# Row-level edits based on the live source, app usage in notes-android, Nextcloud terminology and Swedish UI style.
CHANGES={
'about_app_license':('Den här appen licensieras enligt GNU General Public License, version 3 eller senare.','Skriv ut licensens vedertagna namn och förklara v3+ idiomatiskt; återställ punkt.'),
'about_contribution_tab_title':('Bidra','Flikrubrik för hur användaren kan bidra; verbet är tydligare än det abstrakta ”medverkan”.'),
'about_credits_tab_title':('Medverkande','Krediterna omfattar fler än upphovsmän; välj en inkluderande svensk rubrik.'),
'about_icons_disclaimer_mdi':('Material Design Icons','Behåll det officiella namnet på ikonuppsättningen.'),
'about_icons_disclaimer_mdi_icons':('Alla andra ikoner i appen kommer från %1$s, har skapats av Google Inc. och licensieras enligt Apache License 2.0.','Klargör referensen till ikonuppsättningen och ange licensens vedertagna namn.'),
'about_issues':('Du kan rapportera fel, föreslå förbättringar och önska nya funktioner i GitHubs ärendehanterare: %1$s','Ersätt den oidiomatiska ”problemhanteraren” och skilj tydligt på felrapporter, förbättringsförslag och funktionsönskemål.'),
'about_issues_title':('Ärenden','GitHub Issues är en ärendelista, inte en allmän lista över problem.'),
'about_translate':('Gå med i Nextcloud-gemenskapen på Transifex och hjälp oss att översätta appen: %1$s','Gör uppmaningen idiomatisk och använd en svensk term för community.'),
'about_translators_transifex':('Nextcloud-gemenskapen på %1$s','Använd samma term som i övriga Transifex-texter.'),
'about_version':('Du använder %1$s just nu.','Undvik den onödiga omskrivningen ”för närvarande”.'),
'action_delete_note':('Ta bort anteckningen','Gör åtgärdsnamnet tydligt som en konkret menyåtgärd.'),
'action_favorite':('Favoritmarkera','Svenskt verb för åtgärden Add to favorites.'),
'action_see_details':('Visa detaljer','Källan används som åtgärd för att öppna detaljvyn; ”information” anger inte åtgärden.'),
'add_new_public_share':('Lägg till en ny offentlig delningslänk','Svensk och tydlig benämning på en länk för offentlig delning.'),
'added_content':('Lade till ”%1$s”','Använd svenska typografiska citattecken.'),
'append_to_note':('Lägg till i anteckningen','Bestämd form syftar på anteckningen som åtgärden gäller.'),
'backup':('Vi har upptäckt ett fel i appen som inte går att återställa. Säkerhetskopiera dina osynkroniserade ändringar och töm lagringen för Anteckningar-appen.','Källan har en grammatisk miss; översätt irrecoverable som ett tillstånd som inte går att återställa och behåll varningen.'),
'category_bake':('Bakning','Kategorin grupperas med mat och recept; använd substantivet för bakning.'),
'category_credentials':('Inloggningsuppgifter','Källkommentaren säger att kategorin samlar lösenord och autentiseringsuppgifter.'),
'category_play':('Spel','Källkoden grupperar kategorin med Game och Games under spelikonen; översätt som ämneskategori.'),
'category_readonly':('Skrivskyddad','Read-only är en egenskap hos anteckningen; ”läsbehörighet” beskriver en behörighetsnivå.'),
'category_todo':('Att göra','ToDo är kategorin för uppgifter som ska göras.'),
'category_todos':('Att göra','Använd samma kategorinamn som för singularformen ToDo.'),
'clear_status_after':('Rensa status efter','Befintlig svenska är begriplig och passar etiketten före ett tidsval.'),
'clipboard_no_text_to_copy':('Det fanns ingen text att kopiera till urklipp.','Gör felmeddelandet idiomatiskt och nämn urklippet.'),
'clipboard_unexpected_error':('Oväntat fel när text kopierades till urklipp.','Använd en naturlig sats för fel vid kopiering.'),
'common_delete':('Ta bort','Använd etablerad svensk UI-term i stället för ”radera”.'),
'common_loading':('Laddar…','Använd den typografiska ellipsen konsekvent.'),
'context_based_formatting':('Kontextbaserad formateringsmeny','Popover är en meny som visas i sitt sammanhang; ersätt den engelska termen.'),
'could_not_retrieve_shares':('Det gick inte att hämta delningarna.','Gör felmeddelandet idiomatiskt och undvik att begränsa shares till mappar.'),
'darkmode_system_default':('Följ systeminställningen','Beskriver att appen använder operativsystemets aktuella tema.'),
'direct_editing_error':('Fel vid inläsning av den avancerade redigeraren.','Rich editing syftar på den avancerade redigeraren i appen.'),
'dismiss':('Stäng','Kort svensk knapptext för att avfärda eller stänga en visning.'),
'ecosystem_apps_talk':('Nextcloud Talk','Behåll Nextcloud-appens officiella namn.'),
'error_dialog_check_server':('Servern gav ett ogiltigt svar. Kontrollera om du kan komma åt dina anteckningar via webbgränssnittet.','Använd webbgränssnittet för web interface och återge instruktionen direkt.'),
'error_dialog_check_server_logs':('Det är något fel på Nextcloud-konfigurationen. Kontrollera serverns loggfiler.','Ta bort det oidiomatiska ”ta gärna en titt” och återställ avslutande punkt.'),
'error_dialog_insufficient_storage':('Det finns inget ledigt lagringsutrymme på din Nextcloud-instans. Ta bort några filer så att dina lokala ändringar kan synkroniseras till molnet.','Skilj Nextcloud-lagring från diskutrymme på en lokal disk och förtydliga ändamålet.'),
'error_dialog_min_version':('Anteckningar för Android kräver Nextcloud-appen för Android i version 3.18 eller senare.','Rätta den felaktiga ordföljden och återge minimum version idiomatiskt.'),
'error_dialog_redirect':('Servern svarade med HTTP-statuskod 302. Det kan tyda på att Notes-appen inte är installerad på servern eller att något är felkonfigurerat. Det kan bero på anpassade inställningar i en .htaccess-fil eller på Nextcloud-appar som OID Client.','Dela upp den långa meningen, rätta interpunktionen och behåll produkt- och filnamn.'),
'error_dialog_server_app_enabled':('Kontrollera att Notes-appen är installerad och aktiverad på servern.','Gör instruktionen kort och idiomatisk.'),
'error_dialog_timeout_instance':('Servern svarade inte inom den angivna tiden. Kontrollera att Nextcloud-instansen fungerar som den ska.','Återge running well naturligt och precisera vilken instans som avses.'),
'error_dialog_timeout_toggle':('Kontrollera nätverksanslutningen. Ibland kan det hjälpa att slå av och på mobildata eller Wi-Fi.','Rätta stavfelet, lägg till ”eller” och använd etablerad skrivning av Wi-Fi.'),
'error_dialog_tip_clear_storage':('Du kan tömma lagringen genom att öppna appinformationen och välja Lagring → Rensa lagring. ⚠️ Varning! Då tas osynkroniserade anteckningar bort.','Följ Android-inställningens ”Rensa lagring”, ta bort dubbelmellanslag och återställ pluralbetydelsen.'),
'error_dialog_tip_disable_battery_optimizations':('Inaktivera alla batterioptimeringar för Nextcloud-appen och Anteckningar-appen.','Använd en tydlig instruktion och ett konsekvent svenskt namn för Notes-appen.'),
'error_dialog_tip_files_delete_storage':('Om det inte hjälper att tvångsavsluta båda apparna kan du försöka tömma deras lagring.','Rätta den oidiomatiska formuleringen och använd tvångsavslut som verb.'),
'error_dialog_tip_files_force_stop':('Något verkar vara fel med Nextcloud-appen. Försök att tvångsavsluta både Nextcloud-appen och Anteckningar-appen.','Gör instruktionen och appnamnen konsekventa.'),
'error_dialog_tip_files_outdated':('Nextcloud-appen verkar vara föråldrad. Besök Google Play Butik eller F-Droid för att hämta den senaste versionen.','Ersätt anglicismen ”utdaterad”, skriv appbutikens namn korrekt och återställ saknat ”den”.'),
'error_dialog_tip_token_mismatch_clear_storage':('Om problemet kvarstår kan du försöka tömma lagringen för både Nextcloud-appen och Anteckningar-appen.','Gör instruktionen idiomatisk och ta bort upprepningen av ”problemet”.'),
'error_dialog_tip_token_mismatch_retry':('Tvångsavsluta appen och starta sedan om den. Det kan ha uppstått en felaktig anslutning till Nextcloud-appen.','Rätta den oidiomatiska hjälptexten.'),
'error_dialog_title':('Å nej – vad händer nu? 🙁','Använd svensk interpunktion och blanksteg före emojin.'),
'error_dialog_we_need_info':('Vi behöver följande tekniska uppgifter för att kunna hjälpa dig:','Använd den idiomatiska pluralformen i instruktionen.'),
'error_maintenance_mode':('Servern är i underhållsläge.','”Står i underhållsläge” är mindre idiomatiskt.'),
'error_setting_status_message':('Ett fel uppstod när statusmeddelandet skulle anges!','Rätta den oidiomatiska formuleringen.'),
'error_sync':('Synkroniseringen misslyckades: %1$s','Använd naturlig bestämd form i felmeddelandet.'),
'error_sync_permission':('Du saknar behörighet att spara den här anteckningen. Kontrollera dina behörigheter och försök igen.','Återge permission som behörighet och rätta den oidiomatiska ”din åtkomst”.'),
'error_sync_server_unreachable':('Det gick inte att nå servern. Kontrollera anslutningen och Nextcloud Filer-appen.','Gör den engelska felkonstruktionen idiomatisk och använd appens svenska namn.'),
'error_sync_token':('Anteckningar-appen har förlorat åtkomsten till ditt Nextcloud-konto. Bevilja åtkomst igen för att fortsätta synkronisera.','Rätta den oidiomatiska konstruktionen och behåll åtgärden.'),
'failed_the_remove_share':('Kunde inte ta bort delningen.','Lägg till bestämd form och punkt.'),
'failed_update_ui':('Det gick inte att uppdatera gränssnittet.','Översätt UI till svenska och använd idiomatisk feltext.'),
'file_detail_sharing_fragment_no_contact_app_message':('Det finns ingen app som kan välja kontakter.','Gör systemmeddelandet naturligt.'),
'formatting_help_cbf_body_1':('Ett av Notes-appens viktigaste designmål är att vara ett verktyg utan distraktioner. Du kan ändå formatera text med Markdown. I flera av exemplen nedan kan du använda kortkommandon för att formatera anteckningar utan att skriva in koden.','Rätta flera stav- och språkfel och gör instruktionen idiomatisk.'),
'formatting_help_cbf_body_2':('Markera ett textstycke eller placera markören var som helst. Då visas en snabbmeny med standardalternativ som %1$s, %2$s och %3$s samt alternativ som %4$s och %5$s.','Ersätt ”tryck på markören” och ”popup-meny”; bevara alla platshållare.'),
'formatting_help_cbf_title':('Kontextbaserad formatering','Använd samma vedertagna term som i snabbmenyn.'),
'formatting_help_checkboxes_body_1':('Använd en lista med hakparenteser för att skapa en kryssruta.','Rätta stavfelet och använd rätt pluralform.'),
'formatting_help_checkboxes_title':('Kryssrutor','Checkboxes är kryssrutor, inte en fråga.'),
'formatting_help_code_body_1':('Markdown har flera sätt att formatera kod. Omslut kod som infogas i en textrad med bakåtvända apostrofer:','Rätta den tekniska betydelsen och använd svensk beskrivning av backticks.'),
'formatting_help_code_body_2':('Markdown stöder även avgränsade kodblock, som kan innehålla flera rader utan indrag:','Översätt code fencing begripligt och undvik den obekanta termen ”kodavgränsning”.'),
'formatting_help_code_body_3':('Om du vill använda syntaxmarkering anger du språket:','”Ange språket” beskriver hur kodblocket får rätt syntaxmarkering.'),
'formatting_help_images_body_1':('Länkar måste vara fullständiga webbadresser som börjar med ett protokoll och en domän, eller absoluta sökvägar som börjar med tecknet %1$s.','Rätta ordföljden kring platshållaren och använd svensk term för URL.'),
'formatting_help_images_body_2':('För att följa Markdown-formatet ska du URL-koda specialtecken i bildens webbadress. Ersätt till exempel mellanslag med %1$s i webbadressen.','Ersätt anglicismen ”escape-tecken”, ta bort den dubbla punkten och gör instruktionen tydlig.'),
'formatting_help_lists_body_1':('Ibland vill du skapa en numrerad lista:','Rätta den oidiomatiska artikelanvändningen.'),
'formatting_help_lists_body_5':('Ibland vill du skapa en punktlista:','Komplettera det saknade verbet.'),
'formatting_help_lists_body_6':('Börja en rad med ett bindestreck.','Markdown-listor använder bindestreck, inte tankstreck.'),
'formatting_help_lists_body_7':('Sätt två blanksteg före bindestrecket eller asterisken för att skapa en underpunkt:','Använd rätt svenska namn på tecknen och beskriv underpunkter.'),
'formatting_help_structured_documents_body_1':('Rubriker i flera nivåer kan vara användbara för att strukturera dokument. Inled en rad med %1$s för att skapa en rubrik. Flera %2$s i följd ger rubriker på lägre nivåer.','Rätta stavfelet och förenkla den tekniska beskrivningen.'),
'formatting_help_structured_documents_body_3':('Du kan använda allt från ett %1$s till sex %2$s för olika rubriknivåer.','Rätta det felaktiga subjektet och återställ punkten.'),
'formatting_help_structured_documents_body_4':('Om du vill citera någon skriver du tecknet %1$s i början av raden:','Ta bort blanksteget på slutet och tydliggör var tecknet ska stå.'),
'formatting_help_structured_documents_title':('Strukturerade dokument','Källan är plural.'),
'formatting_help_text_body':('Med Markdown kan du enkelt göra vissa ord %1$sfeta%1$s och andra %2$skursiva%2$s. Du kan %3$stryka över%3$s vissa ord och till och med [länka till Nextcloud](https://nextcloud.com).','Rätta stavfelet och välj naturlig svensk formulering för strike through.'),
'link_share_editing':('Redigering','Källan är namnet på en delningsbehörighet, inte en verbform.'),
'link_share_file_drop':('Endast uppladdning','Källan avser en behörighet som endast tillåter uppladdning.'),
'link_share_view_only':('Endast visning','Återge delningsbehörigheten som en visningsnivå.'),
'menu_details':('Detaljer','”Information” försvagar betydelsen i menyn för anteckningsdetaljer.'),
'new_version_was_created':('En ny version har skapats.','Gör notisen idiomatisk.'),
'no_account_configured_yet':('Inget konto har konfigurerats ännu.','Rätta den oidiomatiska substantivfrasen.'),
'no_actions':('Inga åtgärder är tillgängliga för den här användaren.','Skriv ett naturligt meddelande.'),
'no_browser_available':('Det finns ingen app som kan öppna länkar.','Android visar appar som kan hantera länkar; ”webbläsare” blir för snävt.'),
'no_email_app_available':('Det finns ingen app som kan hantera e-postadresser.','Rätta ordföljden och översätt app till app.'),
'no_notes_yet':('Inga anteckningar ännu.','Använd idiomatisk svensk ordföljd.'),
'no_notes_yet_description':('Tryck på plustecknet (+) för att skapa en ny anteckning.','Rätta blanksteg och gör knappen tydlig.'),
'no_other_accounts':('Du har inte konfigurerat några andra konton ännu.','Rätta källans ordföljd i svenskan.'),
'noteMode_plain_edit':('Enkelt redigeringsläge','Plain edit mode är ett läge, inte en funktion.'),
'noteMode_plain_preview':('Enkel förhandsvisning','Lägg till den saknade bestämningen för läget.'),
'noteMode_remember_last':('Kom ihåg mitt senaste val','Senaste är idiomatiskt för last selection.'),
'noteMode_rich_edit':('Redigeringsläge med formaterad text','Översätt rich edit som redigering med formaterad text.'),
'note_has_been_deleted':('Anteckningen har tagits bort.','Använd etablerad svensk UI-term och bestämd form.'),
'note_share_activity_contact_icon_content_description':('Ikon för kontakt vid anteckningsdelning','Gör den sammansatta beskrivningen tydlig.'),
'note_share_activity_contact_no_permission':('Appen behöver behörighet för att komma åt dina kontakter.','Gör det tydligt vilken behörighet som saknas.'),
'note_share_activity_copy_icon_content_description':('Ikon för att kopiera anteckningens delningslänk','Beskriv ikonens funktion korrekt.'),
'note_share_activity_could_not_retrieve_url':('Det gick inte att hämta webbadressen.','Översätt URL med svensk term.'),
'note_share_activity_external_icon_content_description':('Ikon för extern delning av en anteckning','Gör tillgänglighetsbeskrivningen tydlig.'),
'note_share_activity_more_icon_content_description':('Ikon för fler delningsalternativ','Gör tillgänglighetsbeskrivningen naturlig.'),
'note_share_activity_resharing_not_allowed':('Policy eller behörigheter hindrar vidaredelning.','Använd vedertagen term och ett tydligt verb.'),
'note_share_activity_search_text':('Namn, federerat moln-ID eller e-postadress…','Använd typografisk ellips konsekvent.'),
'note_share_activity_subject_shared_with_you':('”%1$s” har delats med dig','Använd svenska typografiska citattecken.'),
'note_share_activity_you_are_not_allowed_to_share':('Du har inte behörighet att skapa en offentlig delning.','Use offentlig for a public share in this UI.'),
'note_share_created':('Delningen har skapats.','Gör statusmeddelandet idiomatiskt.'),
'note_share_detail_activity_create_share_error':('Det gick inte att skapa en delning.','Gör felmeddelandet idiomatiskt.'),
'note_share_detail_activity_label_empty':('Etiketten får inte vara tom.','Gör valideringsmeddelandet idiomatiskt.'),
'note_share_detail_activity_link_name':('Länkens namn','Gör etiketten tydlig.'),
'note_share_detail_activity_no_share_permission_selected':('Välj minst en behörighet för delningen.','Rätta oidiomatisk konstruktion.'),
'note_share_detail_activity_send_share':('Skicka delningen','Svensk bestämd form för åtgärden.'),
'note_share_detail_activity_set_note':('Välj anteckning','Åtgärden väljer en anteckning, den anger inte innehåll.'),
'note_share_detail_activity_share_copy_link':('Dela och kopiera länken','Gör åtgärdsetiketten idiomatisk.'),
'note_share_detail_activity_share_link_empty_password':('Du måste ange ett lösenord.','Lägg till punkt.'),
'note_share_detail_activity_share_send_note':('Meddelande till mottagaren','Note är text som följer med delningen, inte en ny anteckning.'),
'note_share_detail_activity_share_via_link_hide_download':('Dölj nedladdning','Gör inställningsetiketten kort och idiomatisk.'),
'online_status':('Onlinestatus','Skriv sammansättningen utan engelsk bindestrecksmodell.'),
'pin_to_homescreen':('Fäst på startskärmen','Använd etablerad svensk Android-term.'),
'progress_import':('Importerar anteckning %1$d av %2$d…','Ta bort avslutande blanksteg och använd typografisk ellips.'),
'progress_import_indeterminate':('Importerar anteckningar…','Använd typografisk ellips konsekvent.'),
'share_expiration_date_label':('Upphör %1$s','Expires beskriver framtid, inte ”gick ut”.'),
'share_internal_link_to_file_text':('Den interna delningslänken fungerar bara för användare som har åtkomst till filen.','Gör meningen idiomatisk.'),
'share_internal_link_to_folder_text':('Den interna delningslänken fungerar bara för användare som har åtkomst till mappen.','Gör meningen idiomatisk.'),
'share_no_expiration_date_label':('Ange utgångsdatum','Gör instruktionen kort och naturlig.'),
'share_permission_can_edit':('Kan redigera','Använd etablerad term för redigeringsbehörighet.'),
'share_permission_file_drop':('Filuppladdning','Ersätt det ovanliga ”filinkast” med etablerad svensk term.'),
'share_permission_file_request':('Filbegäran','Använd begriplig term för en begäran om att någon skickar filer.'),
'share_permission_secure_file_drop':('Säker filuppladdning','Använd samma term som för File drop.'),
'share_permission_view_only':('Endast visning','Återge delningsbehörigheten som visningsnivå.'),
'share_permissions':('Delningsbehörigheter','Rätta verbfrasen ”Dela behörigheter”.'),
'share_send_new_email':('Skicka nytt e-postmeddelande','Använd svensk term för email.'),
'share_via_link_unset_password':('Ta bort','I koden används knappen för att ta bort ett valt utgångsdatum.'),
'share_with_title':('Dela med…','Källan är en uppmaning, inte en beskrivning av en redan delad post.'),
'simple_backup':('Säkerhetskopiera','Källan används som knapptext; använd svenskt verb.'),
'settings_file_suffix_description':('Filändelse för nya anteckningar i din Nextcloud','Rätta ”ditt Nextcloud”; inställningen gäller användarens Nextcloud.'),
'settings_font_title':('Teckensnitt med fast bredd','Ersätt monospace med tydlig svensk beskrivning.'),
'settings_lock':('Applås (beta)','Använd kort och naturlig svensk UI-term.'),
'settings_lock_summary':('Enhetens autentiseringsuppgifter','Device credentials syftar på autentisering med enheten.'),
'settings_note_mode_new':('Beteende när anteckningar öppnas','Rätta den trasiga översättningen av opening behaviour.'),
'settings_prevent_screen_capture':('Förhindra skärmbilder','Använd svensk term för screen capture.'),
'settings_show_ecosystem_apps_summary':('Förslag på Nextcloud-appar i navigeringsfältet','Skriv en begriplig beskrivning av vad appväxlaren visar.'),
'settings_wifi_only':('Synkronisera endast via Wi-Fi','Wi-Fi anger anslutningssätt.'),
'share_expiration_date_label':('Upphör %1$s','Använd presens för utgångstid.'),
'share_no_expiration_date_label':('Ange utgångsdatum','Gör instruktionen idiomatisk.'),
'share_via_link_unset_password':('Ta bort','Android-koden använder knappen för att ta bort utgångsdatumet.'),
'share_with_title':('Dela med…','Källan är en uppmaning.'),
'simple_backup':('Säkerhetskopiera','Detta är en knapp som startar en säkerhetskopia.'),
'sort_last_modified':('Sortera efter ändringsdatum','Skriv naturligt svenskt sammansatt uttryck.'),
'status_set_fail_message':('Det gick inte att ange status!','Använd naturlig svensk formulering.'),
'thirtyMinutes':('30 minuter','Format och översättning är korrekta.'),
'widget_entry_fav_contentDescription':('Stjärnikonen används för att markera ett objekt som favorit.','Gör det tydligt att källan beskriver en ikon och lägg till punkt.'),
'widget_not_logged_in':('Logga in i Anteckningar-appen innan du använder den här widgeten.','Gör instruktionen tydlig och direkt.'),
'widget_single_note_note_not_found':('Anteckningen hittades inte.','Använd bestämd form och idiomatisk feltext.'),
'you_have_to_be_connected_to_the_internet_in_order_to_add_an_account':('Du måste vara ansluten till internet för att lägga till ett konto.','Den befintliga översättningen är redan korrekt; detta är en kontrollrad.'),
}
# Plural corrections are separate because each gettext form is checked independently.
PLURAL_CHANGES={
'share_download_limit_description':({'one':'%1$d nedladdning kvar','other':'%1$d nedladdningar kvar'},'Skriv återstående antal naturligt på svenska.'),
'ab_selected':({'one':'%d markerad','other':'%d markerade'},'ActionMode anger hur många objekt som är markerade.'),
'remove_account_message':({'one':'Om du tar bort kontot %1$s försvinner också en osynkroniserad ändring som inte går att återställa.','other':'Om du tar bort kontot %1$s tas också %2$d osynkroniserade ändringar bort permanent.'},'Rätta källans grammatik i svenskan och tydliggör att ändringarna försvinner.'),
}

def req(url,data=None,method=None):
 request=urllib.request.Request(url,data=data,headers=HEADERS,method=method)
 last=None
 for n in range(6):
  try:
   with urllib.request.urlopen(request,timeout=60) as response:return json.load(response)
  except (urllib.error.HTTPError,urllib.error.URLError,TimeoutError) as e:
   last=e; time.sleep(min(2**n,10))
 raise last

def forms(source,target):
 if 'one' in source and 'other' in source:return {'one':target.get('one',''),'other':target.get('other','')}
 return {'other':target.get('other') or next(iter(target.values()),'')}

def placeholders(text):return sorted(re.findall(r'%(?:\d+\$)?(?:\d+)?[sdifg]|\{[^{}]+\}',text))

snapshot=json.loads((OUT/'android-notes-before.json').read_text()); rows=snapshot['rows']; ledger=[]; writes=[]; suggestions=[]
bykey=Counter(r['key'] for r in rows)
if len(rows)!=422 or any(n!=1 for n in bykey.values()):raise RuntimeError('row count or key uniqueness changed')
for pos,r in enumerate(rows,1):
 key=r['key']; before=forms(r['source'],r['target']); after=dict(before); reason='Den befintliga översättningen granskades mot källtext, Android-kodens användning, terminologi, platshållare och svenska skrivregler; den behålls.'
 if key in CHANGES:
  if 'one' in after: raise RuntimeError('single translation configured for plural key '+key)
  after['other']=CHANGES[key][0]; reason=CHANGES[key][1]
 if key in PLURAL_CHANGES:
  after=dict(PLURAL_CHANGES[key][0]);reason=PLURAL_CHANGES[key][1]
 if set(after)!=set(before):raise RuntimeError('form mismatch '+key)
 for form in before:
  s=r['source'].get(form) or r['source'].get('other') or ''
  if placeholders(s)!=placeholders(after[form]):raise RuntimeError('placeholder mismatch '+key+'/'+form)
 if after!=before:
  if r['reviewed']:
   suggestions.append({'key':key,'source_id':r['source_id'],'before':before,'suggested':after,'reason':reason})
   after=before;decision='suggest_locked'
  else:
   writes.append({'row':r,'before':before,'after':after});decision='improve'
 else: decision='keep'
 ledger.append({**r,'review_position':pos,'target_before':before,'target_after':after,'decision':decision,'review_reason':reason,'api_readback':False})
# Exact prewrite check, preserving reviewer flags. Do not retry blindly if the live record differs.
for item in writes:
 r=item['row']; tid=r['translation_id']; live=req(BASE+'/resource_translations/'+tid)['data']['attributes']
 if (live.get('strings') or {})!=item['row']['target']:
  raise RuntimeError('prewrite mismatch: '+r['source_id'])
 if live.get('reviewed')!=r['reviewed'] or live.get('proofread')!=r['proofread']:
  raise RuntimeError('review flags changed before write: '+r['source_id'])
 payload={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':item['after']}}}
 req(BASE+'/resource_translations/'+tid,json.dumps(payload,ensure_ascii=False).encode(),'PATCH')
 live=req(BASE+'/resource_translations/'+tid)['data']['attributes']
 if (live.get('strings') or {})!=item['after']:raise RuntimeError('readback mismatch: '+r['source_id'])
 if live.get('reviewed')!=r['reviewed'] or live.get('proofread')!=r['proofread']:
  raise RuntimeError('review flags changed after write: '+r['source_id'])
 for x in ledger:
  if x['source_id']==r['source_id']:
   x['api_readback']=True;x['reviewed_after']=live.get('reviewed');x['proofread_after']=live.get('proofread');break
# Re-fetch the entire resource to prove all stable IDs and final targets against the ledger.
query='filter%5Bresource%5D='+RESOURCE+'&filter%5Blanguage%5D=l%3Asv&include=resource_string'
url=BASE+'/resource_translations?'+query; fresh=[]
while url:
 page=req(url); included={x['id']:x for x in page.get('included',[]) if x.get('type')=='resource_strings'}
 for x in page.get('data',[]):
  a=x.get('attributes',{}); sr=x.get('relationships',{}).get('resource_string',{}).get('data',{}); st=included.get(sr.get('id'),{}).get('attributes',{})
  fresh.append({'source_id':sr.get('id'),'translation_id':x['id'],'key':st.get('key'),'source':st.get('strings') or {},'target':a.get('strings') or {},'reviewed':a.get('reviewed'),'proofread':a.get('proofread')})
 url=page.get('links',{}).get('next')
if len(fresh)!=422:raise RuntimeError('fresh resource row count mismatch')
lookup={x['source_id']:x for x in fresh}
for x in ledger:
 f=lookup.get(x['source_id'])
 if not f or f['target']!=x['target_after'] or f['source']!=x['source']:
  raise RuntimeError('final API reconciliation mismatch '+x['source_id'])
 x['api_readback']=True;x['reviewed_after']=f['reviewed'];x['proofread_after']=f['proofread']
if any(x['reviewed']!=x['reviewed_after'] or x['proofread']!=x['proofread_after'] for x in ledger):
 raise RuntimeError('review/proofread flags changed')
result={'project':'Nextcloud Notes for Android','resource':'android-notes','date':str(date.today()),'row_count':len(ledger),'rows':ledger}
(OUT/'android-notes-reviewed.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
(OUT/'locked-suggestions.json').write_text(json.dumps({'row_count':len(suggestions),'suggestions':suggestions},ensure_ascii=False,indent=2)+'\n')
final={'project':'Nextcloud Notes for Android','resource':'android-notes','fetched':str(date.today()),'row_count':len(fresh),'rows':fresh}
(OUT/'android-notes-final.json').write_text(json.dumps(final,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows':len(rows),'changed':len(writes),'locked_suggestions':len(suggestions),'empty_targets':sum(not any(v for v in x['target'].values()) for x in fresh),'reviewed_locked':sum(bool(x['reviewed']) for x in fresh),'readback_rows':len(fresh),'decisions':dict(Counter(x['decision'] for x in ledger))},ensure_ascii=False))
