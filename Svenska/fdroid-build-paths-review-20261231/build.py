from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-build-issues-review-20261231/website-docs.sv.po'))
rules={
1488:[('använder maskinkod, såsom Rust, C/C++ eller valfri `libfoo.so`','använder nativ kod, exempelvis Rust, C/C++ eller ett `libfoo.so`-bibliotek')],
1495:[('Rensning av inbyggda bibliotek','Strippning av nativa bibliotek')],
1496:[('Rensning av bibliotek med maskinkod','Strippning av nativa bibliotek'),('stänga av rensningen','stänga av strippningen'),('rensa delade bibliotek','strippa delade bibliotek')],
1498:[('NDK:s `build-id`','`build-id` i NDK')],
1503:[('NDK:s Clang-versionssträng i avsnittet .comment','Clang-versionssträng från NDK i avsnittet `.comment`')],
1509:[('ändrades Android SDK-verktygen så att de [ändrades]','[ändrades] Android SDK-verktygen')],
1518:[('vektorritbara resurser','vektorbaserade ritbara resurser')],
1524:[('ange de optimerade klasserna','ange de klasser som optimeras')],
1530:[('Resursminskning','Borttagning av oanvända resurser')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(1486,1536)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
