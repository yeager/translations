from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-build-fields-review-20261231/website-docs.sv.po'))
rules={
491:[('SDK-platsen i förrådet','SDK-sökvägen i förrådet'),('MYCKET GAMLA','mycket gamla')],
495:[('Det är bra om det är','Det fungerar bra om det är')],
499:[('kataloger,\n    relativa till appens katalog, där ”android update” ska köras','kataloger där ”android update” ska köras,\n    med sökvägar relativa till appens katalog')],
501:[('Det läses','Egenskapen läses')],
512:[('roten\nav katalogstrukturen','roten\ni katalogstrukturen')],
515:[('jar-filer','JAR-filer')],
517:[('name@rev','`name@rev`'),('där name är','där `name` är'),('och rev är','och `rev` är')],
520:[('jar-filer','JAR-filer')],
527:[('ett refererat srclib','ett srclib-bibliotek som det hänvisas till')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(485,530)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
