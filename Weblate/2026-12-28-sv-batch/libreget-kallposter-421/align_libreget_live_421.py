import json,polib,re,collections
units=json.load(open('libreget-en-units-420.json'))
live={x['context']:x['source'][0] for x in units}
p=polib.pofile('libreget-current-proposals.po')
assert len(live)==len(p)==4646
manual={
'tools.ig.account.none_desc':'Logga in på instagram.com med tillägget eller klistra in cookies.txt under Inställningar → Kakor.',
'tools.ig.download.bulk_hint':'En mapp per konto. Pauser mellan länkarna minskar risken för att sessionen flaggas.',
'tools.ig.stories.hint':'Hämtas via API:et och markeras inte som sedda. Händelser för nära vänner visas om de delas med dig.',
'tools.mcp.bridge_off':'Aktivera den lokala bryggan först: Inställningar → Webbläsartillägg.',
'tools.redaction.note':'Svarta rutor över PDF-text tar inte bort den: texten finns kvar. Det här verktyget läser ut den.',
'telegram.nav.new_folder_modal_desc':'Skapar en privat kanal med suffixet [og] som används som mapp.',
'settings.general.start_minimized_desc':'Starta utan fönster i systemfältet.',
'settings.download.video_quality_desc':'Standardkvalitet när inget val gjorts i länkfältet.',
'settings.download.sb_mode_desc':'Ta bort klipper bort avsnitten. Markera lägger till kapitelmarkörer.',
'settings.download.music_hotkey_enabled_desc':'Hämta webbadressen i urklipp som ljud med ett kortkommando.',
'settings.download.music_audio_format_desc':'Format för musikens kortkommando och musiktillägget.',
'settings.browser_ext.description':'Skickar kakor och webbadresser till LibreGet. Packa upp och installera manuellt.',
'settings.browser_ext.hint_safari':'Ingen Safari-version ännu (Mac App Store krävs).',
'settings.storage.description':'Ta bort fil­dubbletter och mät tystnad.'.replace('\u00ad',''),
'settings.storage.dedupe_empty':'Inget lagrat ännu. Kör kontrollen på en hämtningsmapp.',
'settings.storage.dedupe_unmeasurable':'{{objects}} filer lagrade. Utrymmesbesparingen kan inte mätas här.',
'settings.storage.silence_hint':'Mät tystnaden i föreläsningar så att spelaren kan hoppa över den.',
'settings.storage.silence_done':'{{saved}} tystnad hittades. Spelaren kan hoppa över den.',
'settings.storage.portable_active':'Portabelt läge är aktiverat. Data lagras i {{dir}}.',
'settings.storage.portable_macos_notice':'WebView på macOS sparar sessionsdata i ~/Library (issues/227).',
'settings.typography.presets_desc':'Förinställningar för typsnitt, radhöjd och avstånd med ett klick.',
'settings.typography.fonts_desc':'Endast medföljande typsnitt (systemtypsnitt stöds ännu inte).',
'settings.typography.line_height_desc':'Vertikalt avstånd mellan raderna.',
'settings.typography.spacing_desc':'Skala för gränssnittets avstånd: 1,0× standard, 0,85× kompakt och 1,25× luftigt.',
'common.cookie_error_message':'Automatisk identifiering fungerar bara med Firefox. För Chromium-webbläsare importerar du cookies.txt under Inställningar > Hämtning > Kakfil.',
'courses.saved_cookies_hint':'Kakor har hämtats. Logga in med ett klick.',
'nami.cookies_bridge_hint':'Läser webbläsarens kakor för händelser och höjdpunkter.'
}
log=[];d=polib.POFile();d.metadata=p.metadata.copy()
for e in p:
 k=e.msgctxt;assert live[k]==e.msgid,(k,e.msgid,live.get(k))
 if k in manual:
  before=e.msgstr;e.msgstr=manual[k];e.flags=[f for f in e.flags if f!='fuzzy']
  log.append({'key':k,'source':e.msgid,'before':before,'after':e.msgstr})
  d.append(polib.POEntry(msgctxt=k,msgid=e.msgid,msgstr=e.msgstr))
 assert collections.Counter(re.findall(r'\{\{[^{}]+\}\}|(?<!\{)\{\w+\}(?!\})',e.msgid))==collections.Counter(re.findall(r'\{\{[^{}]+\}\}|(?<!\{)\{\w+\}(?!\})',e.msgstr)),k
assert len(log)==27
p.save('libreget-weblate-live-421.po');d.save('libreget-delta-421.po')
base=json.load(open('libreget-en-file-421.json'));values={e.msgctxt:e.msgstr for e in p};seen=set()
def update(obj,path=''):
 for k,v in obj.items():
  key=path+'.'+k if path else k
  if isinstance(v,dict):update(v,key)
  else:obj[k]=values[key];seen.add(key)
update(base);assert seen==set(values)
json.dump(base,open('libreget-sv-live-421.json','w'),ensure_ascii=False,indent=2)
json.dump(log,open('libreget-421-review.json','w'),ensure_ascii=False,indent=2)
print('Weblate-källor',len(p),'manuellt granskade',len(log))
