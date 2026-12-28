import polib
p=polib.pofile('budget-live.po');v=dict((int(i),t) for i,t in (s.split('|',1) for s in open('budget-manual-aj.tsv').read().splitlines()))
v[1068]=open('budget-manual-aj-markdown.txt').read().rstrip('\n')
out=polib.POFile();out.metadata=p.metadata
for i,t in v.items():
 e=p[i];assert not e.msgid_plural and not e.translated(),i
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save('budget-manual-aj.po')
