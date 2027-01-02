from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'Every app in _f-droid.org_':[
 ('håller vi\nvåra data i standardformat\npå platser som är lätta\natt hitta','lagrar vi\nvåra data i standardformat\npå platser som är lätta\natt hitta'),
 ('kan användas för att fråga vilka app-ID:n som finns','kan användas för att ta reda på vilka app-ID:n som finns')],
 'The four main steps of the build cycle':[
 ('De fyra huvudsakliga stegen i byggcykeln är','Byggcykelns fyra huvudsakliga steg är följande:'),
 ('Steget som körs just nu publiceras till _running_.','Information om steget som körs just nu publiceras i _running_.')],
 '[_mirror-monitor_]':[
 ('kontrollerar olika statistikuppgifter om speglar av _f-droid.org_ respektive tredjepartsförråd','kontrollerar olika uppgifter om speglar av _f-droid.org_ respektive förråd från tredje part'),
 ('över alla tillfällen då kontrollerna kördes','med en post för varje gång kontrollerna kördes:')],
 '_verification.f-droid.org_ is a rebuilder':[
 ('är en tjänst för ombyggnad som bygger om de officiella versionerna','är en tjänst som bygger om de officiella versionerna'),
 ('Det finns en JSON-fil per APK som har kontrollerats, där filnamnet följer','För varje kontrollerad APK finns en JSON-fil vars namn följer')],
 '[Binary transparency]':[
 ('Det har aktiverats för Guardian Projects förråd','Den här funktionen har aktiverats för Guardian Projects förråd')]
}
changes=[]
for prefix,subs in rules.items():
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1
 e=matches[0];s=e.msgstr
 for a,b in subs:
  assert a in s,a
  s=s.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=s));e.msgstr=s
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
