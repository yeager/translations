from pathlib import Path
import collections,csv,json,re
p=Path(__file__).resolve().parent
def flat(x,k=''):
 if isinstance(x,dict):
  for a,b in x.items(): yield from flat(b,k+'.'+a if k else a)
 elif isinstance(x,str): yield k,x
rows=[];issues=[];candidates=[]
placeholder=re.compile(r'\{\{[^}]+\}\}|\$\{[^}]+\}|\{[\w.:-]+\}')
neg_en=re.compile(r'\b(?:cannot|can.t|unable|not|never|without|failed|delete|deleted|permanent|warning|password|permission|secret)\b',re.I)
for f in sorted((p/'sv-SE').glob('*.json')):
 a=dict(flat(json.loads((p/'en-US'/f.name).read_text())))
 target=p/'proposed/locales/sv-SE'/f.name
 b=dict(flat(json.loads((target if target.exists() else f).read_text())))
 for k in a.keys() ^ b.keys():issues.append([f.name,k,'key mismatch'])
 for k,en in a.items():
  sv=b.get(k,'');ident=f.stem+'.'+k
  if collections.Counter(placeholder.findall(en))!=collections.Counter(placeholder.findall(sv)):issues.append([f.name,k,'placeholder mismatch'])
  rows.append([ident,en,sv])
  if len(en)>24 and (en==sv or (neg_en.search(en) and len(sv)<len(en)*.72)):
   candidates.append([ident,'unchanged' if en==sv else 'short risk text',en,sv])
for name,head,data in [('source-target.tsv',['key','English','Swedish'],rows),('review-candidates.tsv',['key','reason','English','Swedish'],candidates)]:
 with (p/name).open('w',newline='') as h:
  w=csv.writer(h,delimiter='\t');w.writerow(head);w.writerows(data)
(p/'format.json').write_text(json.dumps({'entries':len(rows),'issues':issues,'review_candidates':len(candidates)},ensure_ascii=False,indent=2)+'\n')
print(len(rows),'entries',len(issues),'format issues',len(candidates),'review candidates')
