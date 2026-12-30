"""Review all installed TMX matches and terminology phrases for a Peach review TSV."""
import csv,json,sys,re,unicodedata
from pathlib import Path
def norm(s):return ' '.join(unicodedata.normalize('NFKC',s).casefold().split())
rows=list(csv.DictReader(open(sys.argv[1],newline=''),delimiter='\t'))
index=json.loads(Path(__file__).with_name('peach-swedish-tm-index.json').read_text())
tm=[dict(id=r['id'],matches=index['matches'][norm(r['engelska'])]) for r in rows if norm(r['engelska']) in index['matches']]
grams={}
for r in rows:
    words=re.findall(r'[\w+-]+',norm(r['engelska']))
    for n in range(1,6):
        for i in range(len(words)-n+1):
            grams.setdefault(' '.join(words[i:i+n]),set()).add(r['id'])
terms=[]
with open('/usr/share/swedish-foss-terminology/termbank-flat.csv',newline='') as f:
    for t in csv.DictReader(f):
        ids=grams.get(norm(t['source']))
        if ids and float(t['confidence'] or 0)>=.95:
            terms.append(dict(ids=sorted(ids),**t))
out=Path(sys.argv[2])
out.write_text(json.dumps(dict(tmx_files=index['files'],tm_matches=tm,terminology_candidates=terms,note='Exact normalized TM matches and phrase matches from the installed FOSS termbank. Contextual review required.'),ensure_ascii=False,indent=2)+'\n')
print('TMX files',index['files'],'matching rows',len(tm),'term candidates',len(terms))
