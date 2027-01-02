from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1551: [('ett märke som visar antalet', 'en siffermarkering som visar antalet')], 1553: [('Webbplatsens titel läggs också till', 'Webbsidans titel läggs också till')], 1554: [('stäng av wifi', 'stäng av Wi-Fi'), ('slå på wifi igen', 'slå på Wi-Fi igen')], 1555: [('rättar också negativa temperaturer i aviseringar', 'rättar också visningen av negativa temperaturer i aviseringar')], 1562: [('”Pro”-motsvarigheter', 'motsvarigheter i Pro-serien')], 1563: [('eller, om än en mer resurskrävande app,', 'eller den mer resurskrävande appen')], 1566: [('Den 35:e Chaos Communications Congress', 'Den 35:e upplagan av Chaos Communication Congress')], 1569: [('osannolika tillsammans', 'osannolika tillsammans:')], 1574: [('en enorm mängd tematiska ”assemblies” som sträcker sig från Burning Man-liknande', 'en mängd tematiska ”assemblies”, från Burning Man-liknande')], 1579: [('Det sammanfattas i deras ärendehanterare om att [göra F-Droid.org till en plats med enbart helt fri programvara]', 'Samtalet sammanfattas i deras ärende om att [bara ha helt fri programvara på F-Droid.org]')], 1580: [('För konsultverksamhet kan människor sedan arbeta med F-Droid inom den organisation de själva väljer.', 'För konsultverksamhet kan man sedan arbeta med F-Droid inom den organisation man själv väljer.')], 1588: [('decentraliserad halvledartillverkning', 'att decentralisera halvledartillverkningen')], 1592: [('Huvudklienten', 'Huvudklienten för')], 1598: [('[Izzys](https://android.izzysoft.de) PHP-bibliotek', 'PHP-biblioteket från [Izzy](https://android.izzysoft.de)')]}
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
