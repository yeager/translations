import polib,xml.etree.ElementTree as ET,json
p=polib.pofile('openhangar-web-actual-context-draft.po')
v={
'This is a one-time historical import':'Detta är en engångsimport av historiska uppgifter',
'I understand that removing these airfields deletes their saved visits and stamp photos from this passport.':'Jag förstår att de sparade besöken och stämpelfotona för dessa flygplatser raderas från det här passet om jag tar bort dem.',
'Enter a valid invitation expiry date.':'Ange ett giltigt utgångsdatum för inbjudan.',
'Enter a valid public-link expiry date.':'Ange ett giltigt utgångsdatum för den offentliga länken.',
'One-click upgrades need a one-time update on the server: the cron job must now run openhangar-launcher.sh, which only runs scripts taken from the signed image.':'Uppgraderingar med ett klick kräver en engångsuppdatering på servern: cron-jobbet måste nu köra openhangar-launcher.sh, som bara kör skript från den signerade avbildningen.'
}
d=polib.POFile();d.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'};log=[]
for e in p:
 if e.msgid in v:
  log.append({'source':e.msgid,'before':e.msgstr,'after':v[e.msgid]});e.msgstr=v[e.msgid];e.flags=[f for f in e.flags if f!='fuzzy'];d.append(e)
assert len(d)==len(v)
p.save('openhangar-weblate-427.po')
r=ET.parse('yumaplayer-sv-weblate-422.xml')
e=next(e for e in r.getroot() if e.attrib['name']=='storage_folder_selected_restart')
log.append({'source':'Storage folder saved. App will restart in 3 seconds.','before':e.text,'after':'Lagringsmappen sparades. Appen startar om efter 3 sekunder.'})
e.text=log[-1]['after']
ET.indent(r,space='    ');r.write('yumaplayer-sv-weblate-427.xml',encoding='utf-8',xml_declaration=True)
d.append(polib.POEntry(msgctxt='storage_folder_selected_restart',msgid=log[-1]['source'],msgstr=log[-1]['after']))
d.save('openhangar-yuma-delta-427.po')
json.dump(log,open('openhangar-yuma-427-review.json','w'),ensure_ascii=False,indent=2)
print('Rättade',len(log))
