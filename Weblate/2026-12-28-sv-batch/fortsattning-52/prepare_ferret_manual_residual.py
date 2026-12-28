import polib
p=polib.pofile('ferret-current.po')
v=dict((int(i),t) for i,t in (s.split('|',1) for s in open('ferret-residual.tsv').read().splitlines()))
out=polib.POFile();out.metadata=p.metadata
for i,t in v.items():
 e=p[i];out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save('ferret-manual-residual.po')
