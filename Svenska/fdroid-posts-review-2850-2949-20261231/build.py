from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-2750-2849-20261231/website-posts.sv.po'))
rules={2854: [['som får den att flyta bättre, hantera översättningar bättre och bli mycket enklare att bygga och anpassa', 'som gör att den fungerar bättre, hanterar översättningar bättre och blir mycket enklare att bygga och anpassa']], 2872: [['skulle det kunna begränsa sig till leverantörer som är systemappar', 'skulle biblioteket kunna begränsas till att bara inkludera leverantören om den är en systemapp']], 2880: [['Tack vare det hårda arbetet av', 'Tack vare det hårda arbete som utförts av']], 2892: [['de många dussin bidragsgivarna', 'de många dussinen bidragsgivare'], ['engagerade sig F-Droid starkt för integritet', 'engagerade sig F-Droid starkt för personlig integritet']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(2850,2950)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
