from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
e=next(e for e in po if e.msgid.startswith('Working on supporting a new format called funding.json'))
before=e.msgstr
after=before.replace('Arbeta med stöd för','Arbete pågår med stöd för').replace('från appprojekt som har skapat funding.json på sin webbplats','från projekt som utvecklar appar och har lagt upp funding.json på sina webbplatser')
assert before!=after and 'appprojekt' not in after
e.msgstr=after
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
f.append(polib.POEntry(msgid=e.msgid,msgstr=after));f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps([dict(source=e.msgid,context=e.msgctxt,before=before,after=after)],ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text(after+'\n')
