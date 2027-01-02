from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'Since Gradle and the Google Android Tools team':[
 ('inte publicerar någon har F-Droid gjort det','inte publicerar någon sådan lista har F-Droid gjort det'),
 ('alla webbadresser som man känner till har publicerats','alla webbadresser som enligt loggen har publicerats'),
 ('som loggprocessen har sett','som loggprocessen har registrerat')],
'[_issuebot_]':[
 ('körs på sammanslagningsförfrågningar för appar och begäranden om paketering','körs för sammanslagningsbegäranden för appar och begäranden om paketering'),
 ('Det finns två ingångar','Det finns två ingångar:')],
'[Usage data]':[
 ('Här är till exempel en vecka med sökmätvärden:','Här är till exempel sökmätvärden för en vecka:')],
'Each _git_ repo':[
 ('Det är inget regelrätt API, men det hör ihop eftersom det använder offentliga projektdata.','Det är inget regelrätt API, men det är närbesläktat eftersom det bygger på offentliga projektdata.'),
 ('Färdiggenererade sidor för vart och ett av de centrala Git-förråden finns här:', 'Förgenererade sidor för vart och ett av de centrala Git-förråden finns här:')]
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
