from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-alt-review-20261231/website-posts.sv.po'))
rules={
2:[('ett användbart angrepp mot en app','ett sätt att utnyttja en sårbarhet i en app')],
4:[('en APK som har signerats med [Guardian Projects](https://guardianproject.info/releases/Checkey-0.1.1.apk) officiella signeringsnyckel för offlinebruk och byggts av f-droid.org','en APK som har byggts av f-droid.org och signerats med [Guardian Projects](https://guardianproject.info/releases/Checkey-0.1.1.apk) officiella signeringsnyckel för offlinebruk')],
6:[('[LEAP](https://leap.se/)s [Bitmask]','[Bitmask]'),('och Guardian Projects [LocationPrivacy]','från [LEAP](https://leap.se/) och [LocationPrivacy]')],
17:[('Hämta sedan adressens innehåll','Hämta sedan filen från adressen')],
18:[('Mot ett nytt årtionde av diskussioner','Segla in i ett nytt årtionde av diskussioner')]
}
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
(d/'reviewed.json').write_text(json.dumps(list(range(20)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
