import pathlib,polib,re,collections,json
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/curvemole/messages-gettext/source.po'))
vals={int(x.split('|',1)[0]):x.split('|',1)[1].replace('halvbred anges','halvbredd anges').replace(chr(92)+'n',chr(10)) for f in sorted(D.glob('curve-core-*.tsv')) for x in f.read_text().splitlines()}
extra={int(k):v for f in sorted(D.glob('core-fixes-*.json')) for k,v in json.loads(f.read_text()).items()}
vals.update({int(k):v for k,v in json.loads((D/'core-formulas.json').read_text()).items()})
out=polib.POFile();out.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i,t in vals.items():
 e=src[i]
 if i in {506,605,606,609,619,620,621}:
  fixes=polib.pofile(str(D/'core-corrections-630.po'))
  t=next(x.msgstr for x in fixes if x.msgid==e.msgid)
 if i in extra:
  if isinstance(extra[i],list):
   t,plural=extra[i]
  else:t=extra[i]
 if e.msgid_plural:
  if i not in extra:plural=json.loads((D/'curve-core-plurals.json').read_text())[str(i)]
  assert collections.Counter(re.findall(r'\{[^{}]+\}',e.msgid_plural))==collections.Counter(re.findall(r'\{[^{}]+\}',plural))
  out.append(polib.POEntry(msgid=e.msgid,msgid_plural=e.msgid_plural,msgctxt=e.msgctxt,msgstr_plural={0:t,1:plural}))
  continue
 assert collections.Counter(re.findall(r'\{[^{}]+\}',e.msgid))==collections.Counter(re.findall(r'\{[^{}]+\}',t)),i
 out.append(polib.POEntry(msgid=e.msgid,msgctxt=e.msgctxt,msgstr=t))
p=D/'manual-reviewed/curvemole/messages-gettext.po';out.save(str(p))
print(len(out))
