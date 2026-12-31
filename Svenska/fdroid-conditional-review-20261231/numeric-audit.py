from pathlib import Path
import polib,re,collections,json
r=Path(__file__).resolve().parent
words={'one':1,'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10,'eleven':11,'twelve':12,'thirteen':13,'fourteen':14,'fifteen':15,'sixteen':16,'seventeen':17,'eighteen':18,'nineteen':19,'twenty':20,
       'ett':1,'en':1,'två':2,'tre':3,'fyra':4,'fem':5,'sex':6,'sju':7,'åtta':8,'nio':9,'tio':10,'elva':11,'tolv':12,'tretton':13,'fjorton':14,'femton':15,'sexton':16,'sjutton':17,'arton':18,'nitton':19,'tjugo':20}
tick=chr(96)
def clean(s):
 s=re.sub(tick*3+r'[\s\S]*?'+tick*3+'|'+tick+'[^'+tick+']*'+tick+r'|https?://[^\s)>]+|<[^>]+>',' ',s)
 s=re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}\b)','',s)
 return s
def nums(s):
 s=clean(s)
 return collections.Counter(re.findall(r'(?<![\w.])\d+(?:\.\d+)*(?![\w.])',s))
out=[]
for file in sorted(r.glob('website-*.sv.po')):
 for i,e in enumerate(polib.pofile(str(file))):
  if not e.msgstr:continue
  a,b=nums(e.msgid),nums(e.msgstr)
  if a==b:continue
  out.append(dict(component=file.name,index=i,missing=dict(a-b),added=dict(b-a),en=e.msgid,sv=e.msgstr))
(r/'numeric-candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Talträffar',len(out))
