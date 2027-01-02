from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
258:[('Du kan också gå med på [forumet]','Du kan också delta i diskussionen på [forumet]')],
268:[('Material Design-ikoner','Ikoner i Material Design-stil')],
273:[('Bidrag och diskussioner tas emot på','Bidrag och diskussioner hör hemma på')],
279:[('problem med batteriförbrukning och prestanda','problem med hög batteriförbrukning och prestanda')],
283:[('Berätta för oss!','Tipsa oss!')],
299:[('Navigera på FragDenStaat','Navigera i FragDenStaat')]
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
