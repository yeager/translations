import json,polib
from pathlib import Path
root=Path(__file__).resolve().parent
p=polib.pofile(str(root.parent/'peach-live-full-audit/catalog.po'))
changes={
 'dev.harvest_performer_links.description': [('De sociala länkar från beeg','De sociala länkarna från beeg')],
 'dev.resync_performer_agency.description': [('Fråga igen vilka skådespelerskorna har kontrakt med nu','Fråga igen vilka byråer skådespelerskorna har kontrakt med nu')],
 'dev.harvest_agency_rosters.description': [('Det är personer byrån har men vi saknar och','Det är personer som byrån har men som vi saknar och')],
}
entries={e.msgctxt:e for e in p}
out=polib.POFile(); out.metadata=p.metadata
delta=[]
for k, replacements in changes.items():
 e=entries[k]; after=e.msgstr
 for before,new in replacements:
  assert after.count(before)==1,(k,before)
  after=after.replace(before,new)
 delta.append(dict(key=k.removeprefix('dev.'),source=e.msgid,before=e.msgstr,after=after))
 out.append(polib.POEntry(msgctxt=k.removeprefix('dev.'),msgid=e.msgid,msgstr=after))
out.save(str(root/'dev.po'))
(root/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
