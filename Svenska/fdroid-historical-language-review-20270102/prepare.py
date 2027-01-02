from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
709:[('Stödet för helskärmsbilder','Stödet för att visa bilder i helskärm')],
711:[('som bara är för testning','som endast finns i testförrådet')],
715:[('ger bättre språk- och aviseringsstöd för Mi Band 3 och påbörjar införandet av statistik över sömnens början och slut','förbättrar språk- och aviseringsstödet för Mi Band 3 och inleder arbetet med statistik över när sömnen börjar och slutar')],
719:[('Finns det något värt att uppmärksamma där kanske det kommer med i nästa TWIF!','Finns det något värt att uppmärksamma där kan det komma med i nästa TWIF!')],
723:[('[Coffee](https://open.source.coffee)','**[Coffee](https://open.source.coffee)**')],
734:[('Isolera övervakande appar eller använd flera konton','Isolera övervakande appar och använd flera konton')]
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
