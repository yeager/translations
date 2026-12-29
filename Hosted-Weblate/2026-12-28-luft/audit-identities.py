"""Audit Babblebird identities using area, file and key together."""
from pathlib import Path
from collections import defaultdict, Counter
import csv, json, hashlib
root=Path(__file__).resolve().parent
snap=json.loads(Path('/tmp/luft-babblebird-live.json').read_text())
out=root/'qa/babblebird';out.mkdir(parents=True,exist_ok=True)
identities=set();by_short=defaultdict(list);counts=Counter()
with (out/'message-identities.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['area','file','key','state','stale','source_sha256','translation_sha256'])
 for area,rows in snap.items():
  for r in rows:
   identity=(area,r['file'],r['key'])
   assert identity not in identities,identity
   identities.add(identity);by_short[(area,r['key'])].append(r)
   t=r['translation'];state=t['state'] if t else 'missing';counts[state]+=1
   digest=lambda s:hashlib.sha256(s.encode()).hexdigest()
   w.writerow([area,r['file'],r['key'],state,bool(t and t['stale']),digest(r['body']),digest(t['body']) if t else '-'])
with (out/'duplicate-keys.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['area','key','file','state','source'])
 for (area,key),rows in sorted(by_short.items()):
  if len(rows)>1:
   for r in rows:w.writerow([area,key,r['file'],r['translation']['state'] if r['translation'] else 'missing',r['body'].replace('\n',' ')])
summary={'identities':len(identities),'states':dict(counts),'duplicate_short_keys':sum(len(v)>1 for v in by_short.values()),'note':'Use area, file and key together. Legacy live-verified.tsv records lack file paths and are historical notes.'}
(out/'identity-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False))
