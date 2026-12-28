import pathlib,json,collections,re
D=pathlib.Path(__file__).parent
src=json.loads((D/'scanopy-source-current.json').read_text())
vals=dict(x.split('|',1) for x in (D/'scanopy-reviewed.tsv').read_text().splitlines())
vals.update({'common_'+k:v for k,v in (x.split('|',1) for x in (D/'scanopy-common.tsv').read_text().splitlines())})
if (D/'scanopy-settings.tsv').exists():
 vals.update({'settings_'+k:v for k,v in (x.split('|',1) for x in (D/'scanopy-settings.tsv').read_text().splitlines())})
if (D/'scanopy-extra.tsv').exists():
 vals.update(dict(x.split('|',1) for x in (D/'scanopy-extra.tsv').read_text().splitlines()))
pat=r'\{[^{}]+\}|%[A-Za-z_][\w]*%|<[^<>]+>'
for k,v in vals.items():
 assert k in src and k!='$schema',k
 assert collections.Counter(re.findall(pat,src[k]))==collections.Counter(re.findall(pat,v)),k
(D/'scanopy-reviewed.json').write_text(json.dumps(vals,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(vals))
