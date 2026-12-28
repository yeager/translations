import polib
p=polib.pofile('budget-current.po')
d=dict(s.split('|',1) for s in open('budget-failed-phrases.tsv').read().splitlines())
out=polib.POFile();out.metadata=p.metadata
for e in p:
 if e.translated() or not e.msgid.startswith('Failed to '):continue
 raw=e.msgid[10:];base,sep,tail=raw.partition(': ')
 if base in d:
  t='Det gick inte att '+d[base]+(sep+tail if sep else '')
  out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save('budget-failed.po');print(len(out))
