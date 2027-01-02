from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'To recap the situation:': [('För att sammanfatta läget gick en webbplats med i fediversum','För att sammanfatta läget: en webbplats gick med i fediversum'),('för bara en halv månad sedan','för bara ett par veckor sedan'),('diskriminering av köns- och sexuella minoriteter','diskriminering av könsminoriteter och sexuella minoriteter')],
'We believe platforms like F-Droid': [('moderera vilket innehåll de ser','styra vilket innehåll de ser'),('beslut att inte märka Fedilab','beslut att inte markera Fedilab med en varning')],
'F-Droid as a project soon celebrates': [('har F-Droids uppdrag varit och är fortfarande att skapa','har F-Droids uppdrag varit att skapa'),('Som projekt har vi','Uppdraget består än i dag. Som projekt har vi')],
}
changes=[]
for prefix,subs in rules.items():
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1
 e=matches[0];s=e.msgstr
 for a,b in subs:
  assert a in s,a
  s=s.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=s));e.msgstr=s
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
