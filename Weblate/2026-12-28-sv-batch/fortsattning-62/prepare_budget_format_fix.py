import polib
p=polib.pofile('budget-current2.po');out=polib.POFile();out.metadata=p.metadata
for i,t in {900:'%1$s måste ha formatet YYYY-MM-DD',933:'Kampanjdatumen måste ha formatet YYYY-MM-DD.'}.items():
 e=p[i];out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save('budget-format-fix.po')
