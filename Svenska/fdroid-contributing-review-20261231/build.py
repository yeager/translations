from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-logcat-review-20261231/website-docs.sv.po'))
rules={
1104:[('vi själva lagrar Description','vi själva lagrar fältet '+chr(96)+'Description'+chr(96))],
1107:[('väntar på test','väntar på testning')],
1108:[('med [granskningsbegäran]','med etiketten [review-requested]')],
1116:[('bygga eller installera','bygga och installera')],
1119:[('lära dig vårt','sätta dig in i vårt')],
1125:[('Det finns två sätt att börja, antingen med ett klonat Git-förråd:','Verktyget kan användas på två sätt. Börja med ett klonat Git-förråd på följande sätt:')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(1085,1126)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
