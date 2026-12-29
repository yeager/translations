from pathlib import Path
import collections,csv,json,re,yaml,os
import ctranslate2,sentencepiece
p=Path(__file__).resolve().parents[1]
root=yaml.safe_load((p/'upstream/config/locales/en.yml').read_text())['en']
def flat(x,k=()):
 if isinstance(x,dict):
  for a,b in x.items():yield from flat(b,k+(a,))
 elif isinstance(x,list):
  for i,b in enumerate(x):yield from flat(b,k+(i,))
 elif isinstance(x,str):yield k,x
entries=dict(flat(root));unique=list(dict.fromkeys(entries.values()))
tm={}
with (p/'qa/main-tm-candidates.tsv').open() as h:
 for r in csv.DictReader(h,delimiter='\t'):
  if r['alternatives']=='1':tm[r['English']]=(r['candidate Swedish'],'TM:'+r['TM sources'])
model=os.path.expanduser('~/.local/share/argos-translate/packages/en_sv')
sp=sentencepiece.SentencePieceProcessor(model_file=model+'/sentencepiece.model')
tr=ctranslate2.Translator(model+'/model',device='cpu',inter_threads=1,intra_threads=2)
def translate(seq):
 if not seq:return []
 out=[]
 for i in range(0,len(seq),32):
  inp=[sp.encode(s,out_type=str) for s in seq[i:i+32]]
  for r in tr.translate_batch(inp,beam_size=4,max_decoding_length=512):
   out.append(sp.decode(r.hypotheses[0]))
 return out
pat=re.compile(r'%\{[^}]+\}|\{\{[^}]+\}\}|\$\{[^}]+\}|<[^>]+>|https?://[^\s]+|%[-\d.]*[a-zA-Z%]|\{[\w.:-]+\}')
todo=[s for s in unique if s not in tm and s.strip()]
outs=translate(todo);result=dict(tm);fallback=[]
for s,t in zip(todo,outs):
 if collections.Counter(pat.findall(s))!=collections.Counter(pat.findall(t)):
  fallback.append(s)
 else:result[s]=(t,'Argos en-sv')
# Translate literal segments around protected markup and variables.
pieces=[];segs={}
for s in fallback:
 parts=pat.split(s);segs[s]=parts
 pieces.extend(x.strip() for x in parts if x.strip())
translated=dict(zip(pieces,translate(pieces)))
for s in fallback:
 parts=segs[s];tokens=pat.findall(s);out=''
 for i,part in enumerate(parts):
  if part.strip():
   lead=part[:len(part)-len(part.lstrip())];tail=part[len(part.rstrip()):]
   out+=lead+translated[part.strip()]+tail
  else:out+=part
  if i<len(tokens):out+=tokens[i]
 result[s]=(out,'Argos segmented, review required')
def rebuild(x):
 if isinstance(x,dict):return {k:rebuild(v) for k,v in x.items()}
 if isinstance(x,list):return [rebuild(v) for v in x]
 if isinstance(x,str):return result.get(x,(x,'unchanged'))[0]
 return x
d=p/'main-draft';d.mkdir(exist_ok=True)
(d/'sv.yml').write_text(yaml.safe_dump({'sv':rebuild(root)},allow_unicode=True,sort_keys=False,width=110))
with (p/'qa/main-draft-review.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['key','English','Swedish draft','origin','review'])
 for k,s in entries.items():
  t,origin=result.get(s,(s,'unchanged'))
  w.writerow(['.'.join(map(str,k)),s,t,origin,'pending'])
print('generated',len(entries),'unique',len(unique),'TM',len(tm),'model',len(todo),'segmented',len(fallback))
