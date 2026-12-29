import json,pathlib,subprocess,collections,re
root=pathlib.Path('spelling-inventory-460');root.mkdir(exist_ok=True)
summary={}
for f in sorted(pathlib.Path('aligned-candidates-459').glob('*.jsonl')):
 rows=[json.loads(l) for l in f.read_text().splitlines()]
 text='\n'.join(x['candidate'] for x in rows if isinstance(x['candidate'],str))
 text=re.sub(r'<[^>]+>|\{[^{}]*\}|\$\d+|%\w+',' ',text)
 r=subprocess.run(['hunspell','-d','sv_SE','-l'],input=text,text=True,capture_output=True,check=True)
 counts=collections.Counter(w.casefold() for w in r.stdout.splitlines())
 (root/(f.stem+'.json')).write_text(json.dumps(counts.most_common(),ensure_ascii=False,indent=2))
 summary[f.stem]=counts.most_common(30)
print(json.dumps(summary,ensure_ascii=False,indent=2))
