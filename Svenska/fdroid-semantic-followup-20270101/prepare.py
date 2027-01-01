from pathlib import Path
import json,polib
base=Path('../fdroid-sv-aligned-20270101')
fixes=[
 ('F-Droid can now be your only app store', 'F-Droid kan nu vara din enda appbutik, helt integrerad i enheten med bakgrundsuppdateringar och smidiga installationer, samtidigt som den fortsätter att erbjuda samma integritet och säkerhet som tidigare.', 'F-Droid kan nu vara din enda appbutik, helt integrerad i enheten med bakgrundsuppdateringar och smidiga installationer, utan att du behöver ge avkall på det integritets- och säkerhetsskydd som F-Droid alltid har erbjudit.'),
 ('A key new concept has been introduced:', 'Varje underkommando för automatisering arbetar bara med ett enda bygge.', 'Varje underkommando för automatisering arbetar bara med ett enda bygge åt gången.'),
 ('Among other things, we still need to improve libraries', 'Vissa viktiga appar, till exempel Mozillas synkroniseringstjänst, använder en lista över godkända pushservrar som motverkar syftet med egen drift. Det vore bra att implementera en bättre mekanism mot SSRF.', 'Vissa viktiga appar, till exempel Mozillas synkroniseringstjänst, använder en lista över godkända pushservrar. Det motverkar syftet med egen drift. Det vore bra att införa ett bättre skydd mot SSRF.'),
 ('The SDK location in the repo is in an old format', 'SDK-platsen i förrådet har ett gammalt format eller så\nförväntar sig _build.xml_ ett sådant.', 'Sökvägen till SDK:t i förrådet har ett gammalt format, eller så\nförväntar sig _build.xml_ ett sådant format.'),
]
report=[]
focus=polib.POFile()
for name in ['docs','pages','posts']:
 p=polib.pofile(str(base/f'website-{name}.sv.po'))
 focus.metadata=p.metadata
 for prefix,before,after in fixes:
  matches=[e for e in p if e.msgid.lstrip(': ').startswith(prefix)]
  if not matches:continue
  assert len(matches)==1
  e=matches[0];assert before in e.msgstr
  old=e.msgstr;e.msgstr=old.replace(before,after,1)
  report.append({'component':name,'source':e.msgid,'before':old,'after':e.msgstr})
  focus.append(e)
 p.save(f'website-{name}.sv.po')
assert len(report)==len(fixes)
focus.save('focused.po')
Path('changes.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
Path('text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
