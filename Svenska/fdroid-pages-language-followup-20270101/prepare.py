from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r.parent/'fdroid-website-readiness-20261231/website-pages.sv.po'))
replacements={
28:('gå med oss','bidra'),
128:('skapare och operatör av','skapare av och ansvarig för'),
304:('Se våra vanliga frågor nedan för svar och tips om donationer.','I avsnittet med vanliga frågor nedan hittar du svar och tips om hur du får ut så mycket som möjligt av din donation.'),
305:('stöder F-Droids öppenhet och gemenskapens förtroende','bidrar till F-Droids öppenhet och stärker förtroendet i gemenskapen'),
308:('Påverkansarbete och rättslig utveckling','Påverkansarbete och rättsliga frågor'),
}
changes=[];f=polib.POFile();f.metadata=p.metadata
for i,(old,new) in replacements.items():
 e=p[i];assert old in e.msgstr,(i,e.msgstr)
 after=e.msgstr.replace(old,new)
 changes.append(dict(index=i,source=e.msgid,before=e.msgstr,after=after))
 e.msgstr=after;f.append(e)
p.save(str(r/'website-pages.sv.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
