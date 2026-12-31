from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-signing-keys-review-20261231/website-docs.sv.po'))
rules={
1375:[('särskilt när det gäller faktakontroll','framför allt för att kontrollera fakta')],
1376:[('De flesta punkterna är föråldrade','De flesta avsnitten är föråldrade')],
1378:[('källkod som går att bygga en APK-fil från','källkod som det går att bygga en APK-fil från')],
1379:[('ant, gradle eller maven','Ant, Gradle eller Maven')],
1380:[('För ant','För Ant'),('För gradle','För Gradle'),('För maven','För Maven')],
1381:[('Källkodshuvud','Filhuvud i källkoden')],
1383:[('källkodsfilerna har filhuvuden','alla källkodsfiler har filhuvuden')],
1388:[('men inte till alternativ','men inte till alternativa appar')],
1394:[('beskriva skillnaderna','beskriva skillnaderna')],
1401:[('går den bästa donationslänken till','bör donationslänken helst gå till')]
}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if before==e.msgstr: continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1366,1406)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
