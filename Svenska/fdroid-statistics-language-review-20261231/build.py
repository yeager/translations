from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-ui-label-review-20261231/website-docs.sv.po'))
rules={
937:[('flera främre servrar med cache','flera frontservrar som cachelagrar dem')],
938:[('för att få har upptäckt den ännu','för att så få har upptäckt den ännu')],
939:[('listan ”Most downloaded”','listan ”Mest hämtade appar” (”Most downloaded”)')],
941:[('efter att ha varit utfasad sedan Android 10','efter att ha markerats som föråldrad i Android 10')],
943:[('fliken ”Nearby”','fliken ”I närheten” (”Nearby”)')]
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
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
