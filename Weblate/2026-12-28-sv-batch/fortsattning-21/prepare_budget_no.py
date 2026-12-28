import pathlib,polib,re
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/nextcloud-budget/budget/source.po'))
a=[e for e in src if e.msgid.startswith('No ')]
v={int(i):t for i,t in (s.split('|',1) for s in (D/'budget-no.tsv').read_text().splitlines())}
out=polib.POFile();out.metadata={'Project-Id-Version':'Nextcloud Budget','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i,t in v.items():
 e=a[i];assert not e.msgid_plural
 t={'No file selected':'Ingen fil har valts','No data available':'Ingen data tillgänglig','No tags yet':'Det finns inga taggar än'}.get(e.msgid,t)
 assert sorted(re.findall(r'%\d+\$[a-z]|%[nsd]|\{\w+\}',e.msgid))==sorted(re.findall(r'%\d+\$[a-z]|%[nsd]|\{\w+\}',t)),i
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save(str(D/'budget-no.po'));print('entries',len(out))
