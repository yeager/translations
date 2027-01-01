from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r.parent/'fdroid-website-docs-sv-review/website-docs.sv.po'))
replacements={
526:('”build”','`build`'),
540:('inbyggd kod','nativ kod'),
546:('assembel<flavors>Release','assemble<flavors>Release'),
1509:('ändrades Android SDK-verktygen så att de [ändrades]','ändrades Android SDK-verktygen [enligt den här ändringen]'),
1532:('Resursminskningen kan dock öka','Verktyget för resursminskning kan dock öka'),
}
changes=[];f=polib.POFile();f.metadata=p.metadata
for i,(old,new) in replacements.items():
 e=p[i];assert old in e.msgstr,(i,old)
 after=e.msgstr.replace(old,new)
 if i==1532:after=after.replace('den minskade','den bearbetade APK-filen')
 if i==1509:after=after.replace('så att de [lade in]','och började [lägga in]')
 changes.append(dict(index=i,source=e.msgid,before=e.msgstr,after=after))
 e.msgstr=after;f.append(e)
p.save(str(r/'website-docs.sv.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')

f.metadata=dict(f.metadata,**{'Project-Id-Version':'F-Droid Swedish documentation review','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
f.save(str(r/'focused.po'))
