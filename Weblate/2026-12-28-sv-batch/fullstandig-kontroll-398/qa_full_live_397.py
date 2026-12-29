import json,glob,re,subprocess,csv,collections,polib
from pathlib import Path
root=Path('full-qa-397');root.mkdir(exist_ok=True)
tm=json.load(open('tm-all-consensus.json'))
terms=collections.defaultdict(set)
with open('../gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for row in csv.DictReader(f):
  try:c=float(row.get('confidence',0))
  except ValueError:continue
  if c>=.99 and row.get('source') and row.get('canonical'):
   terms[row['source'].casefold()].add(row['canonical'])
summary={};candidates=[]
for f in sorted(Path('live-full-review-393').glob('*.json')):
 units=json.loads(f.read_text());p=polib.POFile()
 p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for u in units:
  if not u['source'][0] or not u['target'][0]:continue
  kw=dict(msgctxt=str(u['id']),msgid=u['source'][0])
  if len(u['source'])==len(u['target'])==2:
   kw.update(msgid_plural=u['source'][1],msgstr_plural={0:u['target'][0],1:u['target'][1]})
  else:kw.update(msgstr=u['target'][0])
  if u['fuzzy']:kw['flags']=['fuzzy']
  p.append(polib.POEntry(**kw))
  en=u['source'][0];sv=u['target'][0]
  if en in tm and tm[en]['sv'].casefold()!=sv.casefold():
   candidates.append({'project':f.stem,'kind':'tm','source':en,'target':sv,'suggestion':tm[en]['sv'],'url':u['url']})
  words=re.findall(r'\w+',en.casefold())
  for n in range(1,4):
   for i in range(len(words)-n+1):
    term=' '.join(words[i:i+n])
    if len(term)<6 or term not in terms:continue
    for canonical in terms[term]:
     if canonical.casefold() not in sv.casefold():
      candidates.append({'project':f.stem,'kind':'term','source':en,'target':sv,'term':term,'suggestion':canonical,'url':u['url']})
 path=root/(f.stem+'.po');p.save(str(path))
 lint=root/(f.stem+'-lint.json')
 with lint.open('w') as out:
  subprocess.run(['l10n-lint',str(path),'--format','json'],stdout=out,stderr=subprocess.DEVNULL)
 try:d=json.loads(lint.read_text())
 except ValueError:d={}
 fmt=subprocess.run(['msgfmt','--check','-o','/dev/null',str(path)],capture_output=True,text=True)
 summary[f.stem]={'units':len(units),'translated_entries':len(p),'fuzzy':sum(e.fuzzy for e in p),'web_check':sum(u['has_failing_check'] for u in units),'lint_errors':d.get('errors'),'lint_warnings':d.get('warnings'),'msgfmt_exit':fmt.returncode}
 print(f.stem,len(p),flush=True)
(root/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
(root/'tm-term-candidates.json').write_text(json.dumps(candidates,ensure_ascii=False))
print('Candidates',len(candidates))
