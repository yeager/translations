from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
4235:'Listan nedan innehåller aktuella taxonomiska namn och vanliga synonymer för smittämnenas arter och släkten samt vissa diagnostiska grupper som för närvarande kan registreras i NeoIPC Surveillance.',
4237:'Vi tackar dessa organisationer för att de generöst delar med sig av sina data under en tillåtande licens, vilket gör att de kan användas i NeoIPC Surveillance.',
}
f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
changes=[]
for i,v in fix.items():
 e=p[i];assert e.msgstr and e.msgstr!=v
 changes.append(dict(source=e.msgid,before=e.msgstr,after=v))
 e.msgstr=v;f.append(e)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
