from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'live.po'))
focus=polib.POFile()
focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
changes=[]
for e in po:
 if e.obsolete or not e.msgid.startswith('Transitions with square brackets such as C<[po4a updates po]>'):continue
 assert not e.fuzzy
 before=e.msgstr
 after=before.replace('C<[po4a uppdaterar po]>','C<[po4a updates po]>').replace('C<{uppdatering av master.doc}>','C<{update of master.doc}>')
 assert after!=before and 'C<[po4a updates po]>' in after and 'C<{update of master.doc}>' in after
 changes.append(dict(context=e.msgctxt,source=e.msgid,before=before,after=after))
 e.msgstr=after
 focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=after))
assert len(changes)==1
po.save(str(p/'original.po')) if False else None
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
