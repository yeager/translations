import csv,json,xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'reviewed-rows.json').read_text())
need={r['source'] for r in rows}
hits=defaultdict(set)
for path in sorted(Path('tools/swedish-tm').glob('*.tmx')):
 try:
  for _,tu in ET.iterparse(path,events=('end',)):
   if tu.tag.rsplit('}',1)[-1]!='tu':continue
   vals={}
   for tuv in tu:
    if tuv.tag.rsplit('}',1)[-1]!='tuv':continue
    lang=next((v for k,v in tuv.attrib.items() if k.rsplit('}',1)[-1]=='lang'),'')
    if not lang:continue
    seg=next((c for c in tuv if c.tag.rsplit('}',1)[-1]=='seg'),None)
    if seg is not None:
     txt=''.join(seg.itertext())
     if lang.lower().startswith('en'): vals['en']=txt
     if lang.lower().startswith('sv'): vals['sv']=txt
   if vals.get('en') in need and vals.get('sv'):
    hits[vals['en']].add((path.name,vals['sv']))
   tu.clear()
 except ET.ParseError as e:
  print('PARSE_ERROR',path,e)
term={}
with open('tools/swedish-foss-terminology/termbank-flat.csv',encoding='utf-8-sig',newline='') as f:
 for r in csv.reader(f):
  if len(r)>=2 and r[0] in need:term.setdefault(r[0],set()).add(r[1])
result=[]
for r in rows:
 result.append({'id':r['translation_id'],'source':r['source'],'target':r['target'],'exact_tm_matches':[{'file':f,'target':t} for f,t in sorted(hits.get(r['source'],set()))],'exact_termbank_matches':sorted(term.get(r['source'],set()))})
(D/'tm-term-matches.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('sources',len(need),'exact TM matches',sum(bool(x['exact_tm_matches']) for x in result),'exact termbank matches',sum(bool(x['exact_termbank_matches']) for x in result))
for x in result:
 if x['exact_tm_matches'] or x['exact_termbank_matches']:print(x['source'],'=>',x['target'],'TM',x['exact_tm_matches'][:3],'TB',x['exact_termbank_matches'])
