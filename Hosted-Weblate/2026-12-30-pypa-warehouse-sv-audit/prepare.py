import polib,json
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile(str(p/'live.po'))
out=polib.POFile();out.metadata=live.metadata;delta=[]
for i in [923,924,954,956,1004,1028,1029]:
 e=live[i];before=e.msgstr
 t=before.replace('title="web authentication"','title="webbautentisering"').replace('title="time-based one-time password"','title="tidsbaserat engångslösenord"').replace('title="two factor authentication"','title="tvåfaktorsautentisering"')
 assert t!=before and not e.msgid_plural
 delta.append({'index':i,'context':e.msgctxt,'source':e.msgid,'before':before,'after':t})
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=e.flags,occurrences=e.occurrences))
out.save(str(p/'review.po'))
(p/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(p/'review-text.txt').write_text('\n'.join(e.msgstr for e in out)+'\n')
