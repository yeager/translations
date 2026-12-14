import json,re
from pathlib import Path
import requests,polib
b=Path(__file__).parent
rows=json.loads((b.parent/'android-deck-before.json').read_text())
fix={
 'simple_discard':'Förkasta',
 'about_issues':'Du kan rapportera fel, förbättringsförslag och önskemål om nya funktioner i GitHubs ärendehanterare: %1$s',
 'about_translate':'Gå med i Nextcloud-gemenskapen på Transifex och hjälp oss att översätta den här appen: %1$s',
 'about_app_license':'Den här appen distribueras under GNU General Public License, version 3 eller senare.',
 'about_icons_disclaimer_mdi':'Material Design-ikoner',
 'about_credits_tab_title':'Medverkande',
 'action_card_assign':'Tilldela kortet till mig',
 'action_card_unassign':'Ta bort min tilldelning av kortet',
 'hint_due_date_date':'Förfallodatum',
 'add_list':'Lägg till lista',
 'label_due_at':'Förfaller: %1$s',
 'action_card_unassign':'Ta bort min tilldelning av kortet',
 'label_clear_due_date':'Ta bort förfallodatum',
 'label_clear_start_date':'Ta bort startdatum',
 'account_already_added':'Kontot %1$s har redan lagts till',
 'append_to_description':'Lägg till i beskrivningen',
 'no_cards':'Inga kort ännu',
 'do_you_want_to_archive_all_cards_of_the_list':'Vill du arkivera alla kort i %1$s?',
 'do_you_want_to_archive_all_cards_of_the_filtered_list':'Vill du arkivera alla filtrerade kort i %1$s?',
 'add_a_new_list_using_the_button':'Lägg till en ny lista med plusknappen',
 'add_a_new_card_using_the_button':'Lägg till ett nytt kort med plusknappen',
 'deck_outdated_please_update':'Versionen av Deck-webbappen är för gammal (%1$s). Uppdatera den för att använda Android-appen som klient.',
 'delete_board_message':'Det här tar bort tavlan permanent, inklusive alla listor och kort.',
 'settings_debugging':'Felsökningsloggar',
 'settings_etags':'Använd ETag-värden',
 'settings_etags_summary':'Snabbar upp synkroniseringen',
 'settings_show_external_images_summary':'Läs in externa bilder automatiskt i Markdown-innehåll',
 'unassigned_user':'Tog bort tilldelningen av %1$s',
 'last_background_sync':'Senaste bakgrundssynkroniseringen:',
 'error_create_label':'Det gick inte att skapa etiketten %1$s',
 'maintenance_mode':'Servern är i underhållsläge',
 'error_dialog_title':'Åh nej, vad händer nu? 🙁',
 'error_dialog_tip_clear_storage_might_help':'Om problemet kvarstår kan du försöka rensa lagringen för båda apparna (Nextcloud och Nextcloud Deck) och sedan importera kontot på nytt.',
 'error_dialog_tip_database_upgrade_failed':'Databasuppgraderingen misslyckades. Rapportera problemet och rensa appdata för att kunna använda appen igen.',
 'error_dialog_tip_clear_storage':'Öppna appinformationen och välj Lagring → Rensa lagring.',
 'error_dialog_tip_offline_connection_refused':'Anslutningen nekades. Kontrollera om du kan nå servern i en webbläsare.',
 'error_dialog_tip_offline_connection_timeout':'Anslutningen tog för lång tid. Kontrollera att du är ansluten till internet. Det kan också hända när servern är upptagen.',
 'error_dialog_tip_connection_rejected':'Anslutningen avvisades. Kontrollera om servern skyddas mot överbelastningsattacker. Det här problemet orsakas ofta av servrar som skyddas av Cloudflare.',
 'error_dialog_tip_sync_only_on_wifi':'Om du har aktiverat inställningen ”Synkronisera endast via Wi-Fi” kan du bara synkronisera när du är ansluten till ett Wi-Fi-nätverk.',
 'error_dialog_tip_files_force_stop':'Något verkar vara fel med Nextcloud-appen. Försök att tvångsavsluta både Nextcloud-appen och Nextcloud Deck-appen.',
 'error_dialog_tip_files_delete_storage':'Om det inte hjälper att tvångsavsluta apparna kan du försöka rensa lagringen för båda apparna.',
 'error_dialog_check_server':'Servern gav ett ogiltigt svar. Kontrollera om du kan öppna Deck i webbgränssnittet.',
 'error_dialog_check_server_logs':'Det är något fel med Nextcloud-installationen. Titta i serverns loggfiler.',
 'error_dialog_check_maintenance':'Kontrollera om Nextcloud-instansen är i underhållsläge.',
 'error_dialog_insufficient_storage':'Det finns inget ledigt lagringsutrymme kvar på Nextcloud-instansen. Ta bort några filer så att dina lokala ändringar kan synkroniseras med servern.',
 'error_dialog_we_need_info':'Vi behöver följande tekniska uppgifter för att kunna hjälpa dig:',
 'error_dialog_redirect':'Servern svarade med HTTP-statuskoden 302. Det tyder på att Deck-appen inte är installerad på servern eller att något är felkonfigurerat. Det kan bero på anpassade regler i en .htaccess-fil eller på Nextcloud-appar som OID Client.',
 'error_dialog_user_not_found_in_database':'Den inloggade användaren stämmer inte med användaren i databasen. Om Nextcloud-instansen använder LDAP kan Nextcloud-appen ha sparat ett gammalt användar-ID.',
 'error_dialog_capabilities_not_parsable':'Vi kunde inte hämta information om serverns funktioner. Kontrollera att servern fungerar som den ska och att andra klientappar kan ansluta till Nextcloud.',
 'error_dialog_attachment_upload_failed':'Det gick inte att ladda upp bilagan. Försök dela den på ett annat sätt och rapportera gärna felet till oss.',
 'error_dialog_tip_disable_battery_optimizations':'Stäng av alla batterioptimeringar för Nextcloud och Deck-appen.',
 'error_action_open_deck_info':'Öppna appinformationen',
 'error_action_open_in_browser':'Öppna i webbläsaren',
 'info_box_version_not_supported':'Serverversion %1$s stöds inte. Uppdatera till %2$s.',
 'share_link':'Dela länken',
 'share_content':'Dela innehållet',
 'move_warning':'Varken kommentarer eller bilagor följer med när kortet flyttas till en annan tavla.',
 'clone_board':'Duplicera tavla',
 'cloning_board':'Duplicerar %1$s…',
 'successfully_cloned_board':'%1$s har duplicerats',
 'attachment_does_not_yet_exist':'Bilagan finns ännu inte i Deck',
 'card_does_not_yet_exist':'Kortet finns ännu inte i Deck',
 'widget_stack_header_icon':'Ikon i widgetens sidhuvud',
 'widget_placeholder_icon':'Platshållarikon för widget',
 'no_assigned_label':'Ingen tagg tilldelad',
 'simple_unassign':'Ta bort tilldelningen',
 'clone_cards':'Duplicera kort',
 'simple_clone':'Duplicera',
 'user_avatar':'Användaravatar',
 'take_photo_toggle_torch':'Tänd eller släck ficklampan',
 'copying_logs_to_file':'Kopierar loggar till fil…',
 'account_imported':'Kontot har importerats.',
 'updating_card':'Uppdaterar kortet…',
 'progress_import_indeterminate':'Importerar tavlor…',
 'card_outdated':'Kortets innehåll kan vara inaktuellt.',
 'push_notification_link_empty':'Ett känt problem i Deck-webbappen gör att vi tyvärr inte kan visa kortet. Läs mer här: %1$s',
 'enter_search_term_description':'Ange en sökterm för att hitta kort på den här tavlan',
 'no_search_results_description':'Vi hittade inga kort för den angivna söktermen',
 'filter_overdue':'Förfallna',
 'filter_no_due':'Inget förfallodatum',
 'filter_duedate_title':'Förfallodatum',
 'tag_successfully_added':'%1$s har lagts till',
 'tag_already_exists':'%1$s finns redan',
 'label_clear_color':'Ta bort färg',
 'error_dialog_tip_clear_storage_might_help':'Om problemet kvarstår kan du försöka rensa lagringen för båda apparna (Nextcloud och Nextcloud Deck) och sedan importera kontot på nytt.',
 'error_dialog_tip_files_delete_storage':'Om det inte hjälper att tvångsavsluta apparna kan du försöka rensa lagringen för båda apparna.',
 'simple_order':'Sortering',
 'add_stack_widget':'Lägg till listwidget',
 'add_filter_widget':'Lägg till filterwidget',
 'simple_off':'Av',
 'share_add_to_card':'Lägg till på kortet',
 'share_success':'La till %1$s i %2$s',
 'open_in_browser':'Öppna i webbläsaren',
}
plural_fix={
 'do_you_want_to_delete_the_current_list':{'one':'Det här tar permanent bort %1$d kort från listan.','other':'Det här tar permanent bort %1$d kort från listan.'},
 'do_you_want_to_delete_the_label':{'one':'Det här tar bort etiketten från %1$d kort.','other':'Det här tar bort etiketten från %1$d kort.'},
 'progress_error_count':{'one':'%1$d uppladdningsfel','other':'%1$d uppladdningsfel'},
}
# Keep source's escaped newline tokens (Android resource syntax) and improve the local-restore warning.
restore=next(x for x in rows if x['key']=='restore_warning_message')
rt=restore['target']['other']
rt=rt.replace('Alla användare som dina tavlor delas med måste finnas på servern','Alla användare som du delar tavlorna med måste finnas på servern')
rt=rt.replace('Detta kommer att skriva över all data på servern för det här kontot med din lokala, ofullständiga kopia','Det här ersätter alla data på servern för kontot med den ofullständiga kopian som finns lokalt')
rt=rt.replace('kommer att gå förlorade oåterkalleligt','går förlorade och kan inte återskapas')
rt=rt.replace('Se till att du har antecknat dina lokala ändringar.','Anteckna dina lokala ändringar innan du fortsätter.')
rt=rt.replace('\n','\\n')
fix['restore_warning_message']=rt
fix['settings_restore_server_summary']='⚠️ FARA: Ersätter data på servern med data som finns lokalt. Lokala data innehåller bara en del av informationen och saknar bland annat bilagor och aktiviteter. Du måste autentisera dig igen och starta om appen.'
fix['backup_restore_warning']='Jag godtar att det enbart är mitt ansvar att säkerhetskopiera mina data regelbundet. Verktygen nedan erbjuder begränsade möjligheter till återställning i nödfall och är ingen fullgod lösning för säkerhetskopiering. Använd dem bara när supportteamet rekommenderar det.'
fix['restore_local_backup_warning_title']='⚠️ Varning!'
fix['restore_local_backup_warning_message']='Ändringar som inte har synkroniserats än går förlorade och kan inte återskapas. Anteckna dina lokala ändringar innan du fortsätter.'
fix['settings_restore_local_backup']='Återställ från ögonblicksbild'
fix['restore_local_backup_success']='Databasen har återställts. Appen startas om nu.'
fix['create_local_backup_success']='Ögonblicksbilden har skapats.'
fix['export_database_success']='Ögonblicksbilden har exporterats.'
fix['filter_overdue']='Förfallna'
# Retain a single typographic ellipsis where source uses one.
fix['updating_card']='Uppdaterar kortet…'
fix['cloning_board']='Duplicerar %1$s…'
fix['copying_logs_to_file']='Kopierar loggar till fil…'
fix['progress_import_indeterminate']='Importerar tavlor…'

env={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip()
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
changes=[];locked_proposals=[]
for x in rows:
 key=x['key'];old=x['target'];new=dict(old)
 if key in plural_fix:new.update(plural_fix[key])
 elif key in fix:
  if 'other' in old:new['other']=fix[key]
  elif 'one' in old:new['one']=fix[key]
 if new!=old:
  if x['reviewed']:locked_proposals.append((x,new))
  else:changes.append((x,new))
if changes:
 data=[{'type':'resource_translations','id':x['id'],'attributes':{'strings':t}} for x,t in changes]
 r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':data},timeout=120)
 print('PATCH',r.status_code,'editable_items',len(changes),'review-locked suggestions',len(locked_proposals));r.raise_for_status()
final=[]
placeholder_re=re.compile(r'%(?:\d+\$)?[A-Za-z]')
for x in rows:
 r=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],timeout=45);r.raise_for_status();attrs=r.json()['data']['attributes'];got=attrs.get('strings',{})
 old=x['target'];key=x['key'];desired=dict(old)
 if key in plural_fix:desired.update(plural_fix[key])
 elif key in fix:
  if 'other' in desired:desired['other']=fix[key]
  elif 'one' in desired:desired['one']=fix[key]
 expected=old if x['reviewed'] else desired
 assert got==expected,(key,got,expected)
 z=dict(x);z['old_target']=old;z['suggested_target']=desired if x['reviewed'] and desired!=old else None;z['target']=got;z['reviewed_after']=attrs.get('reviewed',False);z['readback_verified']=True;z['reviewed_this_pass']=True;z['changed']=got!=old;z['review_note']='Radgranskad mot sammanhang, terminologi, språkbruk, böjning, interpunktion och Android-format.' if not x['reviewed'] else 'Radgranskad, men ändringsförslag kan inte skickas eftersom strängen redan är markerad som granskad i Transifex.'
 for form,source in x['source'].items():
  target=got.get(form,'')
  if sorted(placeholder_re.findall(source))!=sorted(placeholder_re.findall(target)):raise RuntimeError('placeholder mismatch: '+key+' '+form)
  if source.count('\\n')!=target.count('\\n'):raise RuntimeError('escaped newline mismatch: '+key+' '+form)
 final.append(z)
(b/'android-deck-reviewed.json').write_text(json.dumps(final,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud Android Deck','PO-Revision-Date':'2026-12-14 00:00+0000','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in final:
 src=x['source'];tgt=x['target']
 if 'one' in src and 'other' in src:e=polib.POEntry(msgctxt=x['key'],msgid=src['one'],msgid_plural=src['other'],msgstr_plural={0:tgt.get('one',''),1:tgt.get('other','')})
 else:e=polib.POEntry(msgctxt=x['key'],msgid=src.get('other',''),msgstr=tgt.get('other',''))
 po.append(e)
po.save(str(b/'android-deck-reviewed.sv.po'))
report={'resource':'o:nextcloud:p:nextcloud:r:android-deck','reviewed_rows':len(final),'changed_rows':sum(x['changed'] for x in final),'proposed_but_locked_rows':sum(x['suggested_target'] is not None for x in final),'api_reviewed_rows':sum(bool(x['reviewed_after']) for x in final),'readback_verified_rows':sum(x['readback_verified'] for x in final),'placeholder_check':'All forms passed','escaped_newline_check':'All escaped newlines passed','changes':[{'key':x['key'],'source':x['source'],'old':x['old_target'],'new':x['target']} for x in final if x['changed']],'locked_suggestions':[{'key':x['key'],'source':x['source'],'current':x['target'],'proposed':x['suggested_target']} for x in final if x['suggested_target'] is not None]}
(b/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='changes'},ensure_ascii=False));print('changes',len(report['changes']))
