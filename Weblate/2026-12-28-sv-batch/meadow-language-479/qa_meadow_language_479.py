import json,subprocess,csv,re,polib
from pathlib import Path
from icu_structure import structure
b=Path(__file__).parent;o=b/'meadow-language-479'
rows=[json.loads(l) for l in (o/'aligned.jsonl').open()]
ref={r['context']:r['source'][0] for r in rows}
(o/'source.json').write_text(json.dumps(ref,ensure_ascii=False,indent=2)+'\n')
txt='\n'.join(r['candidate'] for r in rows)
(o/'text.txt').write_text(txt)
for cmd,name,inp in [(['hunspell','-d','sv_SE','-l'],'hunspell.txt',txt),(['svlang','--json','check','--file',str(o/'text.txt')],'svlang.json',None),(['l10n-lint','--format','json','--language','sv','--reference',str(o/'source.json'),str(o/'meadowboard-sv.json')],'lint.json',None)]:
 p=subprocess.run(cmd,input=inp,text=True,capture_output=True)
 (o/name).write_text(p.stdout)
 print(name,p.returncode,len(p.stdout),p.stderr[:100])
tm=json.loads((b/'tm-all-consensus.json').read_text())
(o/'tm.json').write_text(json.dumps([{'context':r['context'],'source':r['source'][0],'translation':r['candidate'],'memory':tm[r['source'][0]]['sv']} for r in rows if r['source'][0] in tm],ensure_ascii=False,indent=2))
terms={}
with (b.parent/'gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv').open() as f:
 for r in csv.DictReader(f):
  try:c=float(r.get('confidence',0))
  except ValueError:continue
  if c>=.99 and r.get('source') and r.get('canonical'):terms.setdefault(r['source'].casefold(),set()).add(r['canonical'])
h=[]
for r in rows:
 s=r['source'][0];t=r['candidate'].casefold();w=re.findall(r'\w+',s.casefold())
 for n in range(1,4):
  for i in range(len(w)-n+1):
   a=' '.join(w[i:i+n])
   for v in terms.get(a,()):
    if len(a)>4 and v.casefold() not in t:h.append({'context':r['context'],'term':a,'canonical':v})
(o/'term-hints.json').write_text(json.dumps(h,ensure_ascii=False,indent=2))
print('ICU mismatches',sum(structure(r['source'][0])!=structure(r['candidate']) for r in rows),'term hints',len(h))
