from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-repo-guide-review-20261231/website-docs.sv.po'))
rules={
1789:[('i samma ström som de fullständiga utgåvorna','i samma utgivningsflöde som de ordinarie utgåvorna')],
1797:[('med publika och privata nyckeldelar','med publika och privata nycklar')],
1805:[('namnet på nyckellagerfilen som ska skapas','namnet på den nyckellagerfil som ska skapas')],
1809:[('på samma dator som du kopierar APK-filer till och kör `fdroid update` på','på den dator dit du kopierar APK-filerna och där du kör `fdroid update`')],
1811:[('_Version Code_::','_Version Code_:')],
1824:[('Förberedelser och kontroll av efterlevnad','Förberedelser och kontroll av att kraven följs')],
1829:[('i appens ursprungliga Git-förråd','i originalprojektets Git-förråd')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(1786,1836)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
