from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
'Otherwise if you think that an app respects the Inclusion Policy and actually nobody is talking about it in the forum and':''
}
replacements={}
for e in po:
 if e.msgid.startswith('Otherwise if you think that an app respects the Inclusion Policy'):
  replacements[e.msgid]=e.msgstr.replace('Om du tror att appen följer reglerna för inkludering och ingen faktiskt talar om den på forumet','Om du i stället tror att appen följer reglerna för inkludering och ingen på forumet faktiskt har tagit upp den')
 if e.msgid.startswith('First and foremost, Android must'):
  replacements[e.msgid]=e.msgstr.replace('den lokalanpassning du vill lägga till','den lokalinställning du vill lägga till')
assert len(replacements)==2
focus=polib.POFile();focus.metadata=po.metadata
prior={x['source']:x for x in json.loads((p/'changes.json').read_text())} if (p/'changes.json').exists() else {}
changes=[]
for e in po:
 if e.msgid not in replacements:continue
 new=replacements[e.msgid]
 old=prior[e.msgid]['before'] if e.msgstr==new and e.msgid in prior else e.msgstr
 assert old!=new
 changes.append(dict(source=e.msgid,before=old,after=new))
 e.msgstr=new;focus.append(e)
po.save(str(p/'candidate.po'));focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
