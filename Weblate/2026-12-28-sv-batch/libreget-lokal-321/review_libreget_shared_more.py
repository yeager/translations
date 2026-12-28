import json,re,polib
# Reviewed against the corresponding UI key. Ambiguous labels are left pending.
pairs={
'tools.rename.find':'Sök','tools.rename.options':'Alternativ','tools.rename.apply':'Byt namn',
'tools.awake.on':'Håller datorn vaken','tools.awake.stop':'Stoppa',
'tools.wintweaks.group_ui':'Gränssnitt','tools.wintweaks.group_harden':'Härdning',
'tools.wintweaks.rules.show-hidden-files':'Visa dolda filer',
'tools.kde.device':'Enhet','tools.kde.send':'Skicka','tools.kde.sent':'Skickat',
'tools.ocr.languages':'Språk','tools.ocr.copy_all':'Kopiera alla',
'tools.humanize.open_settings':'Öppna inställningar',
'tools.pinterest.export':'Exportera','tools.pinterest.load':'Läs in',
'tools.pinterest.limit':'Gräns','tools.pinterest.filters':'Filter',
'tools.pinterest.only_gif':'GIF-bilder','tools.pinterest.scope':'Omfattning',
'tools.pinterest.select_all':'Markera allt','tools.pinterest.clear':'Rensa',
'tools.pinterest.download_selected':'Hämta markerade','tools.pinterest.download_all':'Hämta alla',
'tools.pinterest.options':'Hämtningsalternativ','tools.pinterest.videos':'Videor',
'tools.pinterest.naming':'Filnamn','tools.pinterest.open_link':'Öppna länk',
'tools.pinterest.board':'Anslagstavla','tools.pinterest.profile':'Profil',
'tools.pinterest.colors':'Färger','tools.pinterest.copy_css':'Kopiera CSS',
'tools.pinterest.copy_json':'Kopiera JSON','tools.pinterest.fmt_csv':'CSV',
'tools.pinterest.fmt_json':'JSON','tools.pinterest.use':'Använd',
'tools.pinterest.html':'Galleri','tools.pinterest.no_results':'Inget hittades.',
'tools.pinterest.more':'Läs in fler','tools.x.posts':'inlägg',
'tools.x.copy_md':'Kopiera Markdown','tools.x.theme_dark':'Mörkt',
'tools.x.card_bg':'Bakgrund','tools.x.card_scale':'Upplösning','tools.x.card_media':'Medier',
'tools.x.save_png':'Spara PNG','tools.x.analyze':'Analysera',
'tools.x.engagement':'Engagemang','tools.x.days':'dagar','tools.x.q_phrase':'Exakt fras',
'tools.x.q_any':'Något av dessa ord','tools.x.q_until':'Till',
'tools.x.feed_latest':'Senaste','tools.x.formats':'Format','tools.x.bm_stage_folder':'Mapp',
'tools.x.run_audit':'Kontrollera nu','tools.x.delay':'Pausa','tools.x.waiting':'Väntar',
'tools.x.archive_folder':'Öppna mapp','tools.x.exp_tweets':'Inlägg',
'tools.x.exp_likes':'Gilla-markeringar','tools.x.exp_followers':'Följare',
'tools.x.exp_following':'Följer','tools.x.exp_not_following_back':'Följer inte tillbaka',
'tools.x.grok_auto':'Automatiskt','tools.x.grok_settings':'Inställningar',
'tools.ig.common.cancel':'Avbryt','tools.ig.grid.audio':'Endast ljud',
'tools.ig.list.empty':'Inget här.','tools.ig.list.more':'Visa fler',
'tools.ig.download.fetch':'Hämta','tools.ig.download.paste':'Klistra in',
'tools.ig.profile.list':'Lista','tools.ig.profile.follows_you':'följer dig',
'tools.ig.profile.go_analytics':'Statistik','tools.ig.follow.unfollow':'Sluta följa',
'tools.ig.follow.report':'Rapportera','tools.ig.snap.new':'Nya följare',
'tools.ig.hashtag.run':'Utforska','tools.ig.hashtag.recent':'Senaste',
'tools.ig.hashtag.avg':'Genomsnitt','tools.ig.giveaway.rules':'Regler',
'tools.ig.giveaway.winners':'Vinnare','tools.ig.giveaway.draw':'Dra lott',
'tools.ig.publish.kind':'Typ','tools.ig.publish.kind_carousel':'Karusell',
'tools.ig.publish.kind_reel':'Kortvideo','tools.ig.publish.caption':'Bildtext',
'tools.ig.publish.published':'Publicerad','tools.ig.publish.scheduled':'Schemalagt',
'tools.ig.publish.bad_time':'Välj en tid i framtiden','tools.ig.publish.queue':'Kö',
'tools.ig.publish.stage_upload':'Laddar upp','tools.pdf.method':'Metod',
'tools.sysclean.to_trash':'Flytta till papperskorgen','tools.sysclean.group_browsers':'Webbläsare',
'tools.sysclean.group_apps':'Program','tools.sysclean.group_dev':'Utvecklarverktyg',
'tools.disk.largest':'Största filerna','tools.disk.trash':'Papperskorg',
'tools.startup.source_startup_folder':'Autostartmapp','tools.uninstall.select':'Välj',
'tools.uninstall.run':'Avinstallera','tools.debloat.show_all':'Visa alla',
'tools.winreg.cat_run':'Autostart','tools.updater.run':'Uppdatera markerade',
'tools.keys.name':'Namn','tools.keys.notes':'Anteckningar','tools.keys.test':'Testa',
'tools.keys.edit':'Redigera','tools.keys.generate':'Generera','tools.mcp.endpoint':'Slutpunkt',
'tools.mcp.hide':'Dölj'
}
a=json.load(open('libreget-shared-pending.json'));done=[];pending=[]
for x in a:
 if x['key'] in pairs:
  x=dict(x,translation=pairs[x['key']],review='context-reviewed-local');done.append(x)
 else:pending.append(x)
json.dump(done,open('libreget-shared-more-reviewed.json','w'),ensure_ascii=False,indent=2)
json.dump(pending,open('libreget-shared-more-pending.json','w'),ensure_ascii=False,indent=2)
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for x in done:p.append(polib.POEntry(msgctxt=x['key'],msgid=x['source'],msgstr=x['translation']))
p.save('libreget-shared-more-reviewed.po')
print('reviewed',len(done),'pending',len(pending))
