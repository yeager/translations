from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1501: [('ett anonymt men icke-privat rum', 'ett anonymt men inte privat rum')], 1503: [('lägsta Android-version har sänkts', 'minimikravet för Android har sänkts'), ('Blackberry-enheter', 'BlackBerry-enheter')], 1504: [('från 1.41.2 till 1.50.3', 'från 1.41.2 till 1.50.3:')], 1510: [('Rätta saknade anpassade fält i vissa profiler', 'Rätta ett fel som gjorde att anpassade fält saknades i vissa profiler')], 1512: [('Pixelfed-kompatibilitet', 'stöd för Pixelfed')], 1518: [('I det här numret önskar vi gott nytt år, Izzys tredje F-Droid-artikel finns på nätet och Europa ska finansiera belöningsprogram för felrapporter i 15 program med öppen källkod.', 'I det här numret önskar vi gott nytt år, berättar att Izzys tredje F-Droid-artikel finns på nätet och att Europa ska finansiera belöningsprogram för säkerhetsfel i 15 program med öppen källkod.')], 1523: [('Det behöver du inte längre vara, vilket del tre av min [@fdroidorg](https://floss.social/@fdroidorg)-serie visar', 'Det behöver du inte längre vara. Det visar del 3 av min [@fdroidorg](https://floss.social/@fdroidorg)-serie:')], 1526: [('[Europeiska kommissionen finansiera belöningsprogram för felrapporter i ett antal projekt med öppen källkod]', '[Europeiska kommissionen finansiera belöningsprogram för säkerhetsfel i ett antal projekt med öppen källkod]')], 1527: [(' via [@kuketzblog](https://social.tchncs.de/users/kuketzblog/statuses/101334611047910088)', '(via [@kuketzblog](https://social.tchncs.de/users/kuketzblog/statuses/101334611047910088))')]}
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,repls in fix.items():
 e=po[i];old=e.msgstr
 for a,b in repls:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(index=i,source=e.msgid,context=e.msgctxt,before=old,after=e.msgstr))
 focus.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
fd,tmp=tempfile.mkstemp(dir=dest.parent)
with os.fdopen(fd,'w') as f:f.write(str(po))
os.chmod(tmp,dest.stat().st_mode & 0o777);os.replace(tmp,dest)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
