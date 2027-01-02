from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
6:[('Nästa två appar i arbetet med reproducerbara byggen är [LEAP](https://leap.se/)s [Bitmask](https://gitlab.com/fdroid/fdroiddata/-/blob/601ada1d675969702606768fdaa55e5e441dc727/metadata/se.leap.bitmaskclient.txt) och Guardian Projects [LocationPrivacy]','Nästa två appar i arbetet med reproducerbara byggen är [Bitmask](https://gitlab.com/fdroid/fdroiddata/-/blob/601ada1d675969702606768fdaa55e5e441dc727/metadata/se.leap.bitmaskclient.txt) från [LEAP](https://leap.se/) och Guardian Projects [LocationPrivacy]')],
13:[('en enkel metod som helt består av fri programvara','en enkel metod som helt bygger på fri programvara')],
17:[('Hämta sedan adressens innehåll','Hämta sedan filen från adressen')],
21:[('För det första går det inte att svara via e-post','För det första gick det inte att svara via e-post')],
25:[('starta ett ämne i kategorin','starta en tråd i kategorin')],
26:[('Till sist en sista inblick','Till sist ger vi en inblick')],
30:[('inte förändrats särskilt mycket sedan [den ursprungliga layouten med tre flikar]','inte förändrats särskilt mycket från [den ursprungliga layouten med tre flikar]')],
83:[('kärnmålet för F-Droids gemenskap','huvudmålet för F-Droids gemenskap')]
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
