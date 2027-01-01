import json,subprocess,re,collections
from pathlib import Path
p=Path(__file__).parent
def get(u):return json.loads(subprocess.check_output(['curl','-fsS','--retry','3','--max-time','30',u]))
head=get('https://api.github.com/repos/woodpecker-ci/woodpecker/commits/main')['sha']
base='https://raw.githubusercontent.com/woodpecker-ci/woodpecker/'+head+'/web/src/assets/locales/en.json'
src=get(base)
old=json.loads((p.parent/'woodpecker-context-followup/en.json').read_text())
meta=get('https://translate.woodpecker-ci.org/api/components/woodpecker-ci/ui/')
def flat(o,prefix=()):
 if isinstance(o,dict):
  for k,v in o.items():yield from flat(v,prefix+(k,))
 else:yield prefix,o
a,b=dict(flat(src)),dict(flat(old))
sv=dict(flat(json.loads((p.parent/'woodpecker-context-followup/sv.json').read_text())))
assert a.keys()==sv.keys()
marks=lambda x:collections.Counter(re.findall(r'{{.*?}}|%\{[^}]+\}',x))
mismatch=[list(k) for k in a if marks(a[k])!=marks(sv[k])]
report={'head':head,'source_unchanged':a==b,'source_keys':len(a),'swedish_keys':len(sv),'placeholder_mismatches':mismatch,'new_lang':meta.get('new_lang'),'component':meta.get('web_url'),'contact_sent':False}
(p/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(report)
