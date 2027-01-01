from pathlib import Path
import polib,json
r=Path(__file__).parent;p=polib.pofile(str(r/'original.po'))
fix={('Compressor control','Release'):'Återgångstid',('Noise reduction control','Release'):'Återgångstid',
(None,'Boost amount'):'Förstärkning',(None,'Automatic Level'):'Automatisk nivåreglering',
(None,'True peak/16 bits'):'Verklig toppnivå/16 bitar',(None,'True peak/24 bits'):'Verklig toppnivå/24 bitar'}
changes=[];f=polib.POFile();f.metadata=p.metadata
for e in p:
 k=(e.msgctxt,e.msgid)
 if e.obsolete or e.fuzzy or k not in fix:continue
 before=e.msgstr;e.msgstr=fix[k]
 if before!=e.msgstr:
  changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,translation=e.msgstr));f.append(e)
assert len(changes)==6
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(e.msgstr for e in f)+'\n')
