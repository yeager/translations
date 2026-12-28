import polib
src=polib.pofile('live-sources/ferret/app/source.po')
allp=polib.pofile('ferret-manual-combined.po')
keys={(src[int(s.split('|',1)[0])].msgctxt,src[int(s.split('|',1)[0])].msgid) for s in open('ferret-manual-a.tsv') if int(s.split('|',1)[0])>=550}
p=polib.POFile();p.metadata=allp.metadata
a=polib.POFile();a.metadata=allp.metadata
for e in allp:
 if (e.msgctxt,e.msgid) in keys:p.append(e)
 else:a.append(e)
a.save('ferret-manual-a.po');p.save('ferret-manual-b.po');print(len(p))
