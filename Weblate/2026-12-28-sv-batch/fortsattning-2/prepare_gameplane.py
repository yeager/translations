import json,pathlib,re,collections
D=pathlib.Path(__file__).parent
src=json.loads((D/'gameplane-source-strings.json').read_text())
vals={int(x.split('|',1)[0]):x.split('|',1)[1].replace(chr(92)+'n',chr(10)) for x in (D/'gameplane-sv.tsv').read_text().splitlines()}
for i,s in enumerate(src):
 if i in vals:continue
 assert 79<=i<=127 or i in (142,143,144,146) or 148<=i<=157,(i,s)
 vals[i]=s
for i,s in enumerate(src):
 t=vals[i]
 assert collections.Counter(re.findall(r'https?://[^\s)]+',s))==collections.Counter(re.findall(r'https?://[^\s)]+',t)),i
out=D/'gameplane-reviewed'
for p in sorted((D/'blocked-sources/gameplane').glob('*/source.export')):
 j=json.loads(p.read_text())
 for v in j.values():v['defaultMessage']=vals[src.index(v['defaultMessage'])]
 folder=out/p.parent.name;folder.mkdir(parents=True,exist_ok=True)
 (folder/'sv.json').write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
 print(p.parent.name,len(j))
