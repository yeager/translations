from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'There are a few main challenges': [('på F-Droid','på F-Droid:')],
'React Native apps have pre-built dependencies': [('JavaScripts system för beroendehantering','JavaScripts system för beroendehantering'),('att komponenterna faktiskt är fri programvara med öppen källkod (FLOSS) och är förenliga','att komponenterna faktiskt är fri programvara med öppen källkod (FLOSS) och är förenliga')],
'The next thing we need, which may not': [
 ('F-Droid använder Debian Stretch för byggsystemet, som inte ens i backports hade en tillräckligt ny version av `node`.','F-Droid använder Debian Stretch för byggsystemet. Inte ens i distributionens backports fanns en tillräckligt ny version av `node`.'),
 ('Det enklaste sättet att få Node var därför att använda en förbyggd binärfil, verifiera dess kontrollsumma och sedan installera `yarn` med `npm`.','Det enklaste sättet att få tag på Node var därför att använda en förbyggd binärfil, kontrollera dess kontrollsumma och sedan installera `yarn` med `npm`.'),
 ('Så här ser det ut','Så här ser det ut:')],
 'Now we should have everything we need to get our React Native': [
 ('ta bort alla ofria beroenden som våra JavaScript-beroenden har hämtat, så här','ta bort de potentiellt ofria beroenden som våra JavaScript-beroenden har hämtat, så här:')],
 'The first three lines are required by all React Native': [
 ('Det är bara React Natives centrala beroenden, som verkligen är fri programvara med öppen källkod.','De anger bara React Natives centrala beroenden, som är fri programvara med öppen källkod.')]
}
changes=[]
for prefix,subs in rules.items():
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1
 e=matches[0];s=e.msgstr
 for a,b in subs:
  assert a in s,a
  s=s.replace(a,b)
 if s==e.msgstr:continue
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=s));e.msgstr=s
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
