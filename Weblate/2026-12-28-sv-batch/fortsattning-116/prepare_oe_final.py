import polib
p=polib.pofile('openexpress-live-now.po');o=polib.POFile();o.metadata=p.metadata
for i,t in {954:'Rapportera en enhet eller ett problem …',2172:'Kodningstyp som inte stöds: {type}'}.items():
 e=p[i];o.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=e.flags))
o.save('oe-final.po')
