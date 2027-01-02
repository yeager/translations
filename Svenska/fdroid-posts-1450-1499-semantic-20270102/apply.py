from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1450: [('men tillåt dem separat för varje tidslinje', 'men du kan tillåta dem för varje tidslinje var för sig')], 1454: [('flera kraschfixar', 'flera rättningar av krascher')], 1455: [('Behörigheterna har nu korrekt format och översättning, har beskrivningar och går att klicka på.', 'Behörigheterna visas nu med rätt formatering och översättning, har beskrivningar och går att klicka på.')], 1459: [('öppna fliken ”Versioner”', 'fälla ut fliken ”Versioner”')], 1460: [('språklig översyn av appinformationen', 'språklig översyn av vyn med appinformation')], 1465: [('I det här numret finns del två av Izzys artikelserie, en artikel om integritet hos ZDF, F-Droid på 35C3 och F-Droid 1.5 som har släppts.', 'I det här numret skriver vi om den andra delen av Izzys artikelserie, en artikel om integritet hos ZDF, F-Droids deltagande på 35C3 och den nya utgåvan F-Droid 1.5.')], 1467: [('del två av **[@Izzy](https://forum.f-droid.org/u/izzy)**s F-Droid-serie', 'den andra delen av F-Droid-serien av **[@Izzy](https://forum.f-droid.org/u/izzy)**')], 1474: [('den första dagen på [35C3]', 'den första dagen av [35C3]')], 1476: [('introducerade F-Droid och 10 av dess bästa appar', 'presenterade F-Droid och 10 av dess bästa appar')], 1488: [('anteckningar på delningar', 'anteckningar på delade objekt')], 1496: [('ett val för att välja nedladdare', 'möjlighet att välja nedladdare')]}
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
