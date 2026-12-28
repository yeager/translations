import json,pathlib,subprocess,csv,re,collections,sys
D=pathlib.Path(__file__).parent
sys.path.append('/usr/lib/python3/dist-packages')
from catalogs import catalog
cache=json.loads((D/'clean-cache.json').read_text())
bank={}
with open('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for r in csv.DictReader(f):
  a,b=r['source'].strip(),r['canonical'].strip()
  try: confidence=float(r['confidence'])
  except ValueError: continue
  words=tuple(re.findall(r'[a-zåäö]+',a.lower()))
  if confidence>=.99 and 2<=len(words)<=4 and b and len(a)<60:bank.setdefault(words,b)
summary={}
for src in sorted(D.glob('live-sources/*/*/source.*')):
 if src.parts[-3]=='gameplane':continue
 key=str(src.parent.relative_to(D/'live-sources')); out=D/'qa'/key;out.mkdir(parents=True,exist_ok=True)
 vals,_=catalog(src); pairs=[(s,cache[s]) for s in vals.values() if s in cache]
 texts=[b for a,b in pairs]
 (out/'text.txt').write_text('\n'.join(x.replace('\n',' ') for x in texts))
 def run(args,inp=None):
  try:return subprocess.run(args,input=inp,capture_output=True,text=True,timeout=180)
  except subprocess.TimeoutExpired:return None
 h=run(['hunspell','-d','sv_SE','-l'], '\n'.join(texts))
 if h:(out/'hunspell-unknown.txt').write_text('\n'.join(sorted(set(h.stdout.splitlines()),key=str.casefold)))
 # Limit svlang to a representative sample because its linguistic analysis is expensive.
 sample='\n'.join(texts[::max(1,len(texts)//200)][:200])[:16000]
 q=run(['svlang','--json','check','--text',sample]) if sample else None
 if q:(out/'svlang-sample.json').write_text(q.stdout or q.stderr)
 hints=[]
 for a,b in pairs:
  words=re.findall(r'[a-zåäö]+',a.lower())
  found=set()
  for i in range(len(words)):
   for n in (2,3,4):
    term=tuple(words[i:i+n])
    if len(term)==n and term in bank and bank[term].casefold() not in b.casefold():
     found.add((' '.join(term),bank[term]))
  if found:hints.append({'source':a,'target':b,'terms':sorted(found)})
 (out/'terminology-hints.json').write_text(json.dumps(hints,ensure_ascii=False,indent=2))
 draft=D/'drafts'/key
 files=list(draft.glob('sv.*'))
 if files:
  l=run(['l10n-lint','--language','sv','--format','json',str(files[0])])
  if l:(out/'l10n-lint.json').write_text(l.stdout or l.stderr)
 summary[key]={'entries':len(vals),'translated_or_tm':len(pairs),'remaining':len(vals)-len(pairs),'hunspell_unique_unknown':len(set(h.stdout.splitlines())) if h else None,'terminology_hints':len(hints),'svlang_sample_max':200}
 print(key,summary[key],flush=True)
(D/'qa-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
