import re,polib,pathlib
p=pathlib.Path(__file__).resolve().parent
s=(p/'live-source-en.po').read_text()
s=re.sub(r'^#(?=[A-Za-z])','# ',s,flags=re.M)
s=re.sub(r'^((?:msgid|msgstr(?:\[\d+\])?|msgctxt)\s+"(?:[^"\\]|\\.)*")\s+#.*$',r'\1',s,flags=re.M)
en={e.msgid:e.msgstr for e in polib.pofile(s) if e.msgid}
sv=polib.pofile(str(p/'sv.po'))
review=polib.POFile()
review.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for e in sv:
 if en.get(e.msgid) and e.msgstr:
  review.append(polib.POEntry(msgctxt=e.msgid,msgid=en[e.msgid],msgstr=e.msgstr))
review.save(str(p/'catalog.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in sv if e.msgstr))
