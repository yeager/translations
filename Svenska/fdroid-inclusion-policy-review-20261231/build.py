from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-contributing-review-20261231/website-docs.sv.po'))
rules={
1127:[('eller med en URL','Eller börja med en URL')],
1135:[('olika mycket information','mer eller mindre information'),('Gradle-baserade','Gradle-baserade')],
1145:[('kärnuppdrag, att erbjuda','kärnuppdrag. Det innebär att erbjuda')],
1147:[('vara fri och öppen programvara','vara fria och ha öppen källkod')],
1149:[('giltiga rättsliga licenser','giltiga licenser'),('vara fria från upphovsrättsligt skydd','vara fria från upphovsrätt')],
1152:[('verktyg paketerade av Debian','verktyg i Debians paketformat'),('vissa verktygskedjor före utgivning','vissa förhandsversioner av verktygskedjor'),('Följande källor får tillhandahålla färdigbyggda binärer','Följande källor får tillhandahålla färdigbyggda binärer:')],
1162:[('det får inte vara svårare att avböja än att godkänna eller presenteras så att användaren sannolikt godkänner utan att läsa','det får inte vara svårare att avböja än att godkänna, och valet får inte presenteras så att användaren sannolikt godkänner utan att läsa')]
}
del rules[1135]
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1126,1166)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
