from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-verification-customization-review-20261231/website-docs.sv.po'))
rules={
1:[('för att göra sin informationssida','för att göra appens informationssida')],
5:[('Sedan utgåva 1.6 av F-Droid-klienten','Från och med version 1.6 av F-Droid-klienten')],
11:[('en post under Vad är nytt','en post under ”Vad är nytt”')],
12:[('en grafikbild','en bild')],
22:[('`a` med `href` är tillåtet','Taggen `a` med `href` är tillåten')],
29:[('sammanslagningsförfrågningar','sammanslagningsbegäranden')],
34:[('den senaste version som det känner till','den senaste version som verktyget känner till')],
38:[('kommentarerna till höger','anmärkningarna till höger')]
}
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
(d/'reviewed.json').write_text(json.dumps(list(range(40)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
