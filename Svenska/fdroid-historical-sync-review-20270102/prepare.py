from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
307:[('sparar nu faktiskt dina profiländringar','_sparar_ nu faktiskt dina profiländringar'),('hemmaflödet','hemflödet')],
309:[('platsleverantörer av typen ”network”','positionsleverantörer av typen ”network”')],
312:[('startikonerna','ikonerna i startprogrammet')],
322:[('har arbetat med att rätta [reproducerbara byggen](https://reproducible-builds.org) för','har arbetat med att få [reproducerbara byggen](https://reproducible-builds.org) att fungera för')],
337:[('läsa in värdfilen på nytt','läsa in hosts-filen på nytt')],
345:[('och börjar sedan rösta','och inleder därefter omröstningen')],
348:[('Vi går in i betatestning av speglar av','Vi börjar betatesta speglar av')]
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
