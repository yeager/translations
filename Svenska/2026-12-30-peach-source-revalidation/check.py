import json,subprocess
from pathlib import Path
p=Path(__file__).parent
repo=Path('/tmp/peach-source-review-20261230')
sha=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+'.'+k if p else k)
 else:yield p,x
singles=json.load(open(p.parent/'peach-format-second-pass-20261230/delta-reviewed.json'))
pairs=json.load(open(p.parent/'peach-plural-review/inputs/pairs.json'))
report={'revision':sha,'components':{}}
for c in ['catalog','manage','server','dev']:
 f=repo/('scripts/locales/en/dev.json' if c=='dev' else 'resources/locales/en/'+c+'.json')
 src=dict(flat(json.loads(f.read_text())))
 rows=[r for r in singles if r['component']==c];pl=[r for r in pairs if r['component']==c]
 mismatches=[]
 for r in rows:
  if src.get(r['key'])!=r['source_english']:mismatches.append(r['key'])
 for r in pl:
  for form in ['one','other']:
   key=r['key']+'_'+form
   if src.get(key)!=r[form]['source']:mismatches.append(key)
 report['components'][c]={'source_file':str(f.relative_to(repo)),'singles':len(rows),'plural_forms':len(pl)*2,'mismatches':mismatches}
(p/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
