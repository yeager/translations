from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-1150-1249-20261231/website-posts.sv.po'))
rules={1250: [('hoppades appar utan en webbadress till ändringsloggen i sina F-Droid-metadata över den här veckan', 'utelämnades den här veckan appar utan webbadress till ändringsloggen i sina F-Droid-metadata')], 1296: [('apprankningar', 'rangordning av appar')], 1298: [('apprankningar', 'rangordning av appar')], 1328: [('@\\\\_hc', '@\\_hc')], 1347: [('hittar nu till', 'kommer nu till')]}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before:continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1250,1350)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
