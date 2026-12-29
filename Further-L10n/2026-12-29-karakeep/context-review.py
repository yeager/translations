from pathlib import Path
import json
p=Path(__file__).resolve().parent
web=p/'proposed/apps/web/lib/i18n/locales/sv/translation.json'
mob=p/'proposed/apps/mobile/lib/i18n/locales/sv.json'
fix={
'sidebar.hide':'Dölj sidofältet','sidebar.show':'Visa sidofältet','headers.merge_tag':'Slå ihop tagg','headers.add_to_lists':'Lägg till i listor',
'home.file_saved':'Filen har sparats','home.uploading_file':'Laddar upp fil…','tags_tab.options':'Taggalternativ','tags_tab.sort_usage':'Sortera efter användning','tags_tab.sort_name':'Sortera efter namn','tags_tab.sort_relevance':'Sortera efter relevans','tags_tab.no_unused':'Du har inga oanvända taggar.',
'tags_tab.delete_unused_message_one':'Detta tar bort {{count}} tagg som inte finns på något bokmärke. Det går inte att ångra.',
'tags_tab.delete_unused_message_other':'Detta tar bort {{count}} taggar som inte finns på något bokmärke. Det går inte att ångra.',
'tags_tab.delete_unused_over_limit':'Detta tar bort fler än {{max}} taggar som inte finns på något bokmärke. Det går inte att ångra.',
'tags_tab.deleted_unused_one':'{{count}} oanvänd tagg borttagen','tags_tab.deleted_unused_other':'{{count}} oanvända taggar borttagna',
'bookmarks.try_reader_view':'Prova läsvyn','bookmarks.failed_load_video':'Det gick inte att läsa in videon','bookmarks.url_section':'URL',
'bookmarks.date_published':'Publiceringsdatum','bookmarks.date_created':'Skapandedatum',
'bulk.added_to_lists_one':'{{count}} bokmärke tillagt','bulk.added_to_lists_other':'{{count}} bokmärken tillagda',
'bulk.removed_from_list_one':'{{count}} bokmärke borttaget från listan','bulk.removed_from_list_other':'{{count}} bokmärken borttagna från listan',
'bulk.recrawl_queued_one':'Ny genomsökning köad för {{count}} bokmärke','bulk.recrawl_queued_other':'Ny genomsökning köad för {{count}} bokmärken',
'bulk.deleted_one':'{{count}} bokmärke raderat','bulk.deleted_other':'{{count}} bokmärken raderade',
'bulk.delete_title_one':'Radera {{count}} bokmärke?','bulk.delete_title_other':'Radera {{count}} bokmärken?',
'lists.merge_list':'Slå ihop lista','lists.merge_into_title':'Slå ihop med ”{{name}}”?','lists.merge_and_delete':'Slå ihop och radera',
'lists.merge_delete_message':'Bokmärken i ”{{source}}” läggs till i ”{{target}}”. ”{{source}}” raderas och eventuella underlistor flyttas till den översta nivån.',
'lists.merge_keep_message':'Bokmärken i ”{{source}}” läggs till i ”{{target}}”. ”{{source}}” lämnas oförändrad.',
'lists.merge_skips_collaborators':'Bokmärken som lagts till av medarbetare slås inte ihop.',
'tags.merge_into':'Slå ihop med…','tags.merge_hint':'Välj taggen som ”{{name}}” ska slås ihop med.',
'tags.merge_confirm_title':'Slå ihop ”{{name}}” med ”{{into}}”?',
'tags.merge_confirm_message':'Bokmärken med taggen ”{{name}}” får i stället taggen ”{{into}}”, och ”{{name}}” raderas. Det går inte att ångra.',
'tags.merged':'Taggarna har slagits ihop','highlights.search_placeholder':'Sök bland markeringar','highlights.color_filter_hint':'Filtrerar markeringar efter den här färgen',
'highlights.no_matching_title':'Inga matchande markeringar','highlights.no_matching_subtitle':'Prova en annan sökning eller färg.',
'highlights.clear_filters':'Rensa filter','highlights.color_unsupported_subtitle':'Uppdatera Karakeep-servern för att filtrera markeringar efter färg.',
'settings.feeds_footer':'Nya artiklar från dessa flöden sparas som bokmärken. Flödena kontrolleras varje timme.',
'settings.feeds_add':'Lägg till flöde','settings.feeds_edit':'Redigera flöde','settings.feeds_import_tags':'Importera taggar',
'settings.feeds_paused':'Pausat','settings.feeds_fetched_ago':'Hämtat {{ago}}','settings.feeds_failed_ago':'Senaste hämtningen misslyckades {{ago}}',
'settings.feeds_actions':'Flödesåtgärder','settings.feeds_fetch_now':'Hämta nu','settings.feeds_fetching':'Hämtar…',
'settings.feeds_fetch_done':'”{{name}}” är uppdaterat','settings.feeds_fetch_failed':'Det gick inte att hämta ”{{name}}”. Kontrollera dess URL.',
'settings.feeds_pause':'Pausa flöde','settings.feeds_resume':'Återuppta flöde','settings.feeds_paused_toast':'Flödet har pausats',
'settings.feeds_resumed_toast':'Flödet har återupptagits','settings.feeds_delete':'Radera flöde',
'settings.feeds_delete_message':'Nya artiklar sparas inte längre. Bokmärken som redan sparats från det här flödet finns kvar i ditt bibliotek.',
'settings.feeds_no_bookmarks':'Artiklar från det här flödet visas här.',
'profile.change_password_hint':'Öppnar din server i webbläsaren. Du kan behöva logga in där först.',
'list_sharing.rss_description':'Alla med länken kan följa listan i en flödesläsare, även om listan inte är offentlig.',
'list_sharing.rss_regenerate_title':'Skapa en ny RSS-länk?',
'list_sharing.rss_turn_off_title':'Stänga av RSS-flödet?',
'list_sharing.rss_link_works_while_public':'Listan är offentlig, så den nuvarande länken fortsätter fungera tills du stänger av offentlig åtkomst.',
'attachments.add_banner':'Lägg till profilbanner','attachments.failed_open_file':'Det gick inte att öppna filen',
'settings.connected_apps.disconnect':'Koppla från','settings.connected_apps.disconnect_title':'Koppla från appen?',
'settings.connected_apps.disconnect_description':'”{{name}}” förlorar åtkomsten till ditt konto omedelbart. För att använda appen igen måste du ansluta den från appen.',
'settings.connected_apps.disconnected':'Appen har kopplats från',
'settings.subscription.referrals.title':'Bjud in en vän',
'settings.subscription.referrals.description':'Dela din inbjudningslänk. När en vän prenumererar på den betalda planen får du en extra månad gratis efter {{days}} dagar.',
'settings.subscription.referrals.description_short':'Dela din inbjudningslänk och få gratis månader när vänner prenumererar.',
'settings.subscription.referrals.your_link':'Din inbjudningslänk',
'settings.subscription.referrals.link_copied':'Inbjudningslänken har kopierats till urklipp',
'settings.subscription.referrals.free_months_earned':'Intjänade gratismånader',
'settings.subscription.referrals.ineligible_free':'Prenumerera på den betalda planen för att få din inbjudningslänk och tjäna gratismånader.',
'settings.subscription.referrals.ineligible_in_app':'Inbjudningslänkar är för närvarande tillgängliga för prenumerationer som betalas via webben.',
'settings.subscription.referrals.ineligible_custom_tier':'Inbjudningsbelöningar är inte tillgängliga för anpassade planer.',
'settings.subscription.referrals.ineligible_payment_failed':'Uppdatera din betalningsmetod för att återaktivera inbjudningsbelöningarna.',
'settings.subscription.referrals.ineligible_canceled':'Börja prenumerera igen för att återaktivera länken och tjäna gratismånader.',
'settings.subscription.referrals.invite_page_description':'Appen för att spara alla slags bokmärken med AI-taggning och fulltextsökning.',
'settings.subscription.referrals.invite_page_cta':'Fortsätt till registreringen','settings.subscription.referrals.signup_referred_notice':'Du blev inbjuden av en vän.',
'admin.misconfigurations.db_wal_mode.title':'Databasens WAL-läge',
'admin.misconfigurations.db_wal_mode.description':'WAL-läget gör databasen snabbare och låter läsningar ske samtidigt som skrivningar. Aktivera det om inte databasen ligger på en nätverksenhet.',
'lists.collaborators.added_by':'Tillagt av {{name}}','search.in_collection':'Sök i {{name}}',
'oauth.authorize_client':'Auktorisera {{client}}','oauth.application':'Applikation: {{uri}}',
'oauth.allow':'Tillåt','oauth.allowing':'Tillåter…','oauth.deny':'Neka','oauth.denying':'Nekar…',
'oauth.invalid_request':'Ogiltig begäran','oauth.trust_warning':'Tillåt endast applikationer du litar på.',
'oauth.permissions.offline_access':'Förbli ansluten utan att behöva logga in igen.',
}
def setkeys(path):
 d=json.loads(path.read_text())
 for k,v in fix.items():
  cur=d;parts=k.split('.')
  try:
   for x in parts[:-1]: cur=cur[x]
   if parts[-1] in cur:cur[parts[-1]]=v
  except (KeyError,TypeError):pass
 path.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
for f in [web,mob]:setkeys(f)
print('Applied contextual corrections to web and mobile catalogs')
