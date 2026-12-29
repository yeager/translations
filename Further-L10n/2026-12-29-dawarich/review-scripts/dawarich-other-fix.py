from pathlib import Path
import yaml
p=(Path(__file__).resolve().parents[1]/'proposed/config/locales')
fixes={
'devise':{
'devise.email_not_configured':'E-post är inte konfigurerad på den här servern, så meddelandet kan inte skickas. Kontakta serveradministratören för hjälp.',
'devise.confirmations.send_instructions':'Du får ett e-postmeddelande med instruktioner för att bekräfta din e-postadress om några minuter.',
'devise.confirmations.send_paranoid_instructions':'Om din e-postadress finns i vår databas får du ett meddelande med instruktioner för att bekräfta den om några minuter.',
'devise.failure.already_authenticated':'Du är redan inloggad.',
'devise.failure.invalid':'Ogiltigt %{authentication_keys} eller lösenord.',
'devise.failure.not_found_in_database':'Ogiltigt %{authentication_keys} eller lösenord.',
'devise.failure.unauthenticated':'Du måste logga in eller registrera dig innan du fortsätter.',
'devise.mailer.unlock_instructions.subject':'Instruktioner för att låsa upp kontot',
'devise.mailer.email_changed.subject':'E-postadressen har ändrats',
'devise.mailer.password_change.subject':'Lösenordet har ändrats',
'devise.omniauth_callbacks.failure':'Det gick inte att autentisera dig via %{kind} eftersom ”%{reason}”.',
'devise.omniauth_callbacks.success':'Du har autentiserats via ditt %{kind}-konto.',
'devise.passwords.no_token':'Du kan bara öppna den här sidan via ett e-postmeddelande för lösenordsåterställning. Om du följde en sådan länk, kontrollera att du använde hela URL:en.',
'devise.passwords.send_paranoid_instructions':'Om din e-postadress finns i vår databas får du en länk för lösenordsåterställning om några minuter.',
'devise.passwords.updated':'Ditt lösenord har ändrats. Du är nu inloggad.',
'devise.passwords.updated_not_active':'Ditt lösenord har ändrats.',
'devise.registrations.destroyed':'Ditt konto har schemalagts för borttagning. Hej då!',
'devise.registrations.signed_up':'Välkommen! Du har registrerat dig.',
'devise.registrations.signed_up_but_inactive':'Du har registrerat dig. Vi kunde dock inte logga in dig eftersom ditt konto ännu inte är aktiverat.',
'devise.registrations.signed_up_but_locked':'Du har registrerat dig. Vi kunde dock inte logga in dig eftersom ditt konto är låst.',
'devise.registrations.signed_up_but_unconfirmed':'Ett meddelande med en bekräftelselänk har skickats till din e-postadress. Följ länken för att aktivera ditt konto.',
'devise.registrations.update_needs_confirmation':'Ditt konto har uppdaterats, men vi måste verifiera din nya e-postadress. Kontrollera din e-post och följ bekräftelselänken för att bekräfta den nya adressen.',
'devise.registrations.updated':'Ditt konto har uppdaterats.',
'devise.registrations.updated_but_not_signed_in':'Ditt konto har uppdaterats, men eftersom lösenordet ändrades måste du logga in igen.',
'devise.sessions.signed_in':'Du har loggat in.',
'devise.sessions.signed_out':'Du har loggat ut.',
'devise.sessions.already_signed_out':'Du har loggat ut.',
'devise.unlocks.unlocked':'Ditt konto har låsts upp. Logga in för att fortsätta.',
'errors.messages.confirmation_period_expired':'måste bekräftas inom %{period}. Begär en ny.',
'errors.messages.expired':'har upphört att gälla, begär en ny',
'errors.messages.not_saved.one':'1 fel hindrade %{resource} från att sparas:',
'errors.messages.not_saved.other':'%{count} fel hindrade %{resource} från att sparas:',
},
'geocoding_test':{
'admin.settings.show.geocoding.test_latitude':'Latitud','admin.settings.show.geocoding.test_longitude':'Longitud',
'admin.settings.show.geocoding.test_coordinates_hint':'Gör en sökning med de sparade inställningarna. Ange båda koordinaterna eller lämna båda tomma för att använda 51.3402, 12.3712. Koordinaterna sparas inte.',
'admin.settings.test_geocoding.invalid_coordinates':'Ange både latitud (−90 till 90) och longitud (−180 till 180) som giltiga tal, eller lämna båda tomma för att använda standardkoordinaterna.',
},
'map_notes':{
'notes.flash.saved':'Anteckningen har sparats','notes.flash.deleted':'Anteckningen har tagits bort','notes.form.note':'Anteckning','notes.form.delete_this_note':'Ta bort den här anteckningen?','notes.form.cancel':'Avbryt','notes.index.to':'Till','notes.index.clear':'Rensa','map.maplibre.note_modal.map_note':'Kartanteckning','map.maplibre.settings_panel.notes':'Anteckningar','map.maplibre.settings_panel.add_note':'Lägg till anteckning','javascript.messages.click_on_the_map_to_place_a_note_esc_to':'Klicka på kartan för att placera en anteckning. Tryck på Esc för att avbryta.','shared.links.map_notes.notes':'Anteckningar','shared_links.map_notes_toggle.label':'Visa mina kartanteckningar','ux_p2.sharing.sections.show_map_notes':'Kartanteckningar',
'shared_links.map_notes_toggle.hint':'Visar texten och tiden för anteckningar om den här perioden, oavsett var de skrevs. Anteckningar du skriver senare om perioden visas också.',
},
'trip_detection':{
'trip_detection.merge.title':'Slå ihop resor',
'trip_detection.merge.hint':'Välj två eller fler på varandra följande resor. Endast automatiska resor som är oredigerade och odelade samt saknar anteckningar visas. Den sammanslagna resan behåller det tidigaste namnet och omfattar tiden mellan resorna.',
'trip_detection.merge.confirm':'Ersätta de valda resorna med en redigerad resa? Detta kan inte ångras.',
'trip_detection.merge.success':'Resorna har slagits ihop. Rutten och avståndet beräknas på nytt.',
'trip_detection.merge.invalid':'Det gick inte att slå ihop resorna. Välj resor som följer direkt på varandra och försök igen.',
'trip_detection.fallback_name':'Resa, %{range}',
'trip_detection.range.same_year.pattern':'%{start} – %{end}',
'trip_detection.notifications.one.title':'Resa hittad: %{name}',
'trip_detection.notifications.one.content':'Dawarich hittade en ny resa i din historik. <a href="%{url}">Öppna resan</a>',
'trip_detection.notifications.many.title.other':'Hittade %{count} resor',
'trip_detection.homes.title':'Jag bor eller bodde här',
'trip_detection.homes.help':'Om ”Från” lämnas tomt gäller perioden från första gången du registrerades här. Om ”Till” lämnas tomt betyder det att du fortfarande bor här.',
'trip_detection.homes.remove_confirm':'Ta bort perioden? Datumen raderas och resor som hittats automatiskt för perioden kan tas bort.',
'trip_detection.homes.end_before_start':'”Till” kan inte vara före ”Från”.',
'trip_detection.homes.live_here_at':'Jag bor på %{place}',
'trip_detection.homes.open_home_note_html':'Du har redan ett hem utan slutdatum: %{places}. Om du har flyttat anger du där när du lämnade det.',
'trip_detection.filter.manual':'Skapade av mig','trip_detection.filter.detected':'Hittade automatiskt',
'trip_detection.hints.tagged_home':'”%{place}” har taggen ”%{tag}”, men en tagg anger inte ditt hem. Klicka på ”Jag bor här” bredvid platsen.',
'trip_detection.hints.tagged_home_link':'Visa platser med taggen ”%{tag}”',
'trip_detection.hints.long_absence':'Dawarich hoppade över en vistelse borta från hemmet som varade längre än %{duration}. Om du bodde någon annanstans då, lägg till det tidigare hemmet.',
'trip_detection.hints.add_home':'Lägg till ett hem på sidan Platser',
'trip_detection.hints.new_home_place':'Finns det inte i listan? Lägg till det som en ny plats.',
'trip_detection.onboarding.intro':'Dawarich använder ditt hem för att hitta dina resor automatiskt. Dela din position eller klicka på kartan och bekräfta sedan.',
'trip_detection.onboarding.use_my_location':'Använd min position',
'trip_detection.onboarding.skip':'Hoppa över','trip_detection.onboarding.location_denied':'Din position kunde inte hämtas. Klicka på kartan för att placera ditt hem eller ange det senare på sidan Platser.',
'trip_detection.onboarding.home_saved':'Ditt hem har sparats. Dawarich kommer att leta efter dina resor.',
'trip_detection.onboarding.home_exists':'Du har redan ett hem. Du kan ändra det på sidan Platser.',
}}
for name,fix in fixes.items():
 f=p/(name+'.sv.yml'); d=yaml.safe_load(f.read_text())
 for k,v in fix.items():
  cur=d['sv']
  for x in k.split('.')[:-1]: cur=cur[x]
  cur[k.split('.')[-1]]=v
 f.write_text(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=100))
 print(name,len(fix))
