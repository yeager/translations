import glob,json,os,collections,xml.etree.ElementTree as ET,csv,subprocess,re
from pathlib import Path
base=Path('weblate-sv-batch-20261228')
out=base/'tools-audit-471';out.mkdir(exist_ok=True)
root=Path('/tmp/sv-review-tools-471')
rows={}
for p in sorted((base/'aligned-candidates-468').glob('*.jsonl')):
 rows[p.stem]=[json.loads(s) for s in p.open()]
sources={s for rr in rows.values() for r in rr for s in r['source'] if s}
tm=collections.defaultdict(collections.Counter)
for p in sorted((root/'swedish-tm').rglob('*.tmx')):
 try:
  for _,e in ET.iterparse(p,events=('end',)):
   if e.tag=='tu':
    langs={t.get('{http://www.w3.org/XML/1998/namespace}lang','').lower().split('-')[0]:''.join(t.find('seg').itertext()) for t in e.findall('tuv') if t.find('seg') is not None}
    if langs.get('en') in sources and langs.get('sv'):tm[langs['en']][langs['sv']]+=1
    e.clear()
 except (ET.ParseError, OSError) as exc: print(p,exc,flush=True)
print('TM',len(tm),flush=True)
terms={}
with (root/'swedish-foss-terminology/termbank-flat.csv').open() as f:
 for r in csv.DictReader(f):
  if r['source'] in sources: terms[r['source']]=r['canonical']
summary={}
for name,rr in rows.items():
 conflicts=[]
 for i,r in enumerate(rr):
  if len(r['source'])!=1 or not isinstance(r['candidate'],str):continue
  s=r['source'][0];v=r['candidate']
  if s in tm and v not in tm[s]:
   conflicts.append({'index':i,'context':r['context'],'source':s,'candidate':v,'tm':tm[s].most_common(5)})
  if s in terms and terms[s]!=v:
   pass
 (out/(name+'-tm.json')).write_text(json.dumps(conflicts,ensure_ascii=False,indent=2))
 summary[name]={'rows':len(rr),'tm_conflicts':len(conflicts),'exact_terminology_hits':sum(1 for r in rr if len(r['source'])==1 and r['source'][0] in terms)}
 print(name,summary[name],flush=True)
(out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
