from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'What we have now gives us':[
 ('Det har blivit bättre, men är fortfarande inte där det borde vara.','Stabiliteten har förbättrats, men är fortfarande inte tillräcklig.')],
'The good news is that running the emulator':[
 ('Det goda är att det nu är tillräckligt stabilt att köra emulatorn i Docker för att folk ska bygga saker kring det','Det glädjande är att det nu är tillräckligt stabilt att köra emulatorn i Docker för att utvecklare ska kunna bygga lösningar kring det'),
 ('GNU/Linux-körare','GNU/Linux-körmiljöer')],
'The [microg system-image repository]':[
 ('Det finns för närvarande två avbildningar','Det finns för närvarande två avbildningar:')],
'To keep development on using emulator images':[
 ('tips, knep, fallgropar och ny utveckling','tips, knep, fallgropar och nya utvecklingar:' )]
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
