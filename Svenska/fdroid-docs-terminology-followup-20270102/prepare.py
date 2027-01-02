from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for e in po:
 before=e.msgstr
 after=before.replace('sammanslagningsförfrågningarna','sammanslagningsbegärandena').replace('sammanslagningsförfrågningar','sammanslagningsbegäranden').replace('sammanslagningsförfrågan','sammanslagningsbegäran')
 if after==before: continue
 assert 'merge request' in e.msgid.lower(),e.msgid[:100]
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=after))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=after,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
print(len(changes))
