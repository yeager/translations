import pathlib,polib,re
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/nextcloud-budget/budget/source.po'))
a=[e for e in src if e.msgid.startswith(('Invalid ','Cannot ','Could not '))]
v={int(i):t for i,t in (s.split('|',1) for s in (D/'budget-errors.tsv').read_text().splitlines())}
out=polib.POFile();out.metadata={'Project-Id-Version':'Nextcloud Budget','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i,t in v.items():
 e=a[i];assert sorted(re.findall(r'%\d+\$[a-z]|%[nsd]|\{\w+\}',e.msgid))==sorted(re.findall(r'%\d+\$[a-z]|%[nsd]|\{\w+\}',t)),i
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save(str(D/'budget-errors.po'));print('errors',len(out))
