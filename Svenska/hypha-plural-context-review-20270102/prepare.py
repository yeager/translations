from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
singles={'Revision':'Version'}
plurals={
'Determining %(submission_count)s submission as "%(action_name)s"':{
0:'Beslut om %(submission_count)s ansökan: ”%(action_name)s”',
1:'Beslut om %(submission_count)s ansökningar: ”%(action_name)s”'},
'%(counter)s invoice selected':{
0:'%(counter)s vald faktura',1:'%(counter)s valda fakturor'}
}
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=n != 1;'}
for e in po:
 if e.obsolete or e.fuzzy:continue
 if e.msgid in singles:
  v=singles[e.msgid]
  changes.append(dict(context=e.msgctxt,source=e.msgid,before=e.msgstr,after=v))
  e.msgstr=v;focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=v))
 elif e.msgid in plurals:
  v=plurals[e.msgid]
  changes.append(dict(context=e.msgctxt,source=e.msgid,before=dict(e.msgstr_plural),after=v))
  e.msgstr_plural=v
  focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgid_plural=e.msgid_plural,msgstr_plural=v))
assert len(changes)==3,len(changes)
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(v for e in focus for v in (e.msgstr_plural.values() if e.msgid_plural else [e.msgstr]))+'\n')
print('Prepared',len(changes))
