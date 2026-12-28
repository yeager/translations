import polib,sys,re,collections
b=sys.argv[1];p=polib.pofile('openexpress-live-now.po');out=polib.POFile();out.metadata=p.metadata
pat=r'\{[^{}]+\}|%(?:\([^)]+\))?[sdif]'
for line in open('oe-batch-'+b+'.tsv').read().splitlines():
 i,*t=line.split('|');i=int(i);e=p[i];assert not e.translated(),i
 t=[s.replace(chr(92)+'n','\n') for s in t]
 assert len(t)==(2 if e.msgid_plural else 1),i
 for src,dst in zip([e.msgid,e.msgid_plural] if e.msgid_plural else [e.msgid],t):
  assert collections.Counter(re.findall(pat,src))==collections.Counter(re.findall(pat,dst)),(i,src,dst)
 kw={'msgid_plural':e.msgid_plural,'msgstr_plural':dict(enumerate(t))} if e.msgid_plural else {'msgstr':t[0]}
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,flags=[f for f in e.flags if f!='fuzzy'],**kw))
out.save('oe-batch-'+b+'.po');print(len(out))
