from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-build-output-review-20261231/website-docs.sv.po'))
rules={
574:[('något av följande värden som beskriver','ett eller flera av följande värden som beskriver')],
578:[('appen främjar','appen gör reklam för')],
582:[('appen blivit proprietär','appen blivit kommersiell')],
583:[('en körande instans','en instans som körs')],
584:[('användar- eller aktivitetsdata spåras eller läcker','data om användare eller aktiviteter spåras eller läcker'),('en datainsamlande nätverkstjänst','en nätverkstjänst som samlar in data')],
586:[('varför appen är avstängd','varför appen inte publiceras')],
588:[('det här valfria fältet till','det valfria fältet till')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(573,592)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
