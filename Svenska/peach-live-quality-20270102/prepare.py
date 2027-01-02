from pathlib import Path
import json,polib
p=Path(__file__).parent
d=json.loads((p/'dev.sv.json').read_text());en=json.loads((p/'dev.en.json').read_text())
fix={
 'trash_junk.reviewLowConfidence':'En post i raderingslistan har en bekräftelse med tillförlitlighet under 0,95',
 'job_status.frameTrafficReference':None,
}
changes=[];po=polib.POFile()
for k,new in fix.items():
 a=k.split('.');sub=d
 for s in a[:-1]:sub=sub[s]
 old=sub[a[-1]]
 src=en
 for s in a:src=src[s]
 if new is None:
  assert old.endswith('En kontaktkarta från 115 med direktanslutning är cirka 285 MB.')
  new=old.replace('En kontaktkarta från 115 med direktanslutning','En bildkarta med nio miniatyrbilder via direktanslutning till 115')
 sub[a[-1]]=new
 changes.append(dict(component='dev',key=k,source=src,before=old,after=new))
 po.append(polib.POEntry(msgctxt=k,msgid=src,msgstr=new))
(p/'dev.candidate.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'focused.txt').write_text('\n'.join(x.msgstr for x in po)+'\n')
