import json,glob,re
from pathlib import Path
rules=[
 ('before-after',r'\bbefore\b',r'\b(efter|därefter)\b',r'\b(före|innan|föregående|tidigare)\b'),
 ('after-before',r'\bafter\b',r'\b(före|innan)\b',r'\b(efter|därefter|sedan|senare)\b'),
 ('increase-decrease',r'\b(increase|increases|increasing)\b',r'\b(minska\w*|sänk\w*|lägre)\b',r'\b(öka\w*|höj\w*|större|högre)\b'),
 ('decrease-increase',r'\b(decrease|decreases|decreasing)\b',r'\b(öka\w*|höj\w*|högre)\b',r'\b(minska\w*|sänk\w*|lägre|mindre)\b'),
 ('enable-disable',r'\b(enable|enabled|enabling)\b',r'\b(inaktiver\w*|avaktiver\w*|avstäng\w*)\b',r'\b(aktiver\w*|påslagen|tillkoppl\w*)\b'),
 ('disable-enable',r'\b(disable|disabled|disabling)\b',r'\b(aktiver\w*|påslagen|tillkoppl\w*)\b',r'\b(inaktiver\w*|avaktiver\w*|avstäng\w*|avslagen)\b'),
 ('left-right',r'\bleft\b',r'\b(höger\w*)\b',r'\b(vänster\w*|kvar\w*|återstå\w*)\b'),
 ('right-left',r'\bright\b',r'\b(vänster\w*)\b',r'\b(höger\w*|rätt\w*|korrekt\w*|behörighet\w*)\b'),
 ('minimum-maximum',r'\b(minimum|minimal|lowest)\b',r'\b(maximum|maxim\w*|högst|högsta)\b',r'\b(minim\w*|lägst|lägsta|minst)\b'),
 ('maximum-minimum',r'\b(maximum|maximal|highest)\b',r'\b(minim\w*|lägst|lägsta|minst)\b',r'\b(maxim\w*|högst|högsta)\b'),
]
out=[]
for f in sorted(glob.glob('live-full-review-393/*.json')):
 for u in json.load(open(f)):
  en=' '.join(u['source']);sv=' '.join(u['target'])
  if not sv:continue
  for name,src,wrong,right in rules:
   if re.search(src,en,re.I) and re.search(wrong,sv,re.I) and not re.search(right,sv,re.I):
    out.append(dict(project=Path(f).stem,rule=name,source=en,target=sv,url=u['url'],context=u['context']))
Path('semantic-contrasts-394.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
for k in sorted(set(x['project'] for x in out)):
 xs=[x for x in out if x['project']==k];print(k,len(xs))
 for x in xs[:4]:print(' ',x['rule'],x['source'][:75],'=>',x['target'][:85])
