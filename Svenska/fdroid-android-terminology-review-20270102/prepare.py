from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
1144:[('en inställning för filtrerade taggar','en inställning för att filtrera taggar')],
1146:[('en annan inbyggd app','en annan Android-app')],
1157:[('totalsträckskryptering','end-to-end-kryptering'),('en lättviktig avgrening','en resurssnål avgrening')],
1158:[('global konfiguration i den exporterade konfigurationsfilen','export av den globala konfigurationen till konfigurationsfilen')],
1198:[('en rättning för att Android Oreo avslutar appen','en rättning som hindrar Android Oreo från att avsluta appen')],
1199:[('en ruta för att slå på och av brandväggen','en snabbinställningsruta för att slå på och av brandväggen')]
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
