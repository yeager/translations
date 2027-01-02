from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
1943:[('varianterna med fri respektive proprietär programvara har slagits ihop','de separata varianterna med fri respektive proprietär programvara har slopats')],
1947:[('dialogrutan ”Tryck för att lägga till en enhet”','en ny dialogruta för mappar med texten ”Tryck för att lägga till en enhet”')],
1948:[('mediekälla och fotokomprimering','mediekälla och komprimeringsnivå för foton')],
1952:[('filtrerade filtyper','filtyper som filtrerats bort'),('valfri prioritering vid filinläsning','möjlighet att anpassa prioriteringen vid filinläsning')],
1959:[('huvudvyns nedre fält','fältet längst ned i huvudvyn')]
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
