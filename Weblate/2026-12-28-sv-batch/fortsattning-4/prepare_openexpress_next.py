import pathlib,polib,json,re,collections,sys
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/openexpress/openexpress/source.po'))
out=polib.POFile();out.metadata=polib.pofile(str(D/'openexpress-manual.po')).metadata
forms=json.loads((D/'openexpress-plural-forms.json').read_text())
lo=int(sys.argv[1]);hi=int(sys.argv[2])
for line in (D/'openexpress-manual.tsv').read_text().splitlines():
 i,t=line.split('|',1);i=int(i)
 if not lo<=i<=hi:continue
 e=src[i];t=t.replace(chr(92)+'n','\n')
 pat=r'\{[^{}]+\}|%(?:\([^)]+\))?[sdif]'
 for a,b in [(e.msgid,t)]+([(e.msgid_plural,forms[str(i)])] if e.msgid_plural else []):
  assert collections.Counter(re.findall(pat,a))==collections.Counter(re.findall(pat,b)),i
 kw={'msgstr_plural':{0:t,1:forms[str(i)]},'msgid_plural':e.msgid_plural} if e.msgid_plural else {'msgstr':t}
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,flags=[f for f in e.flags if f!='fuzzy'],**kw))
out.save(str(D/'openexpress-next.po'));print(len(out))
