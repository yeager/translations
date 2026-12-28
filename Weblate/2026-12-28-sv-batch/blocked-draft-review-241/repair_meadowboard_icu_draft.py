import os
os.environ['OMP_NUM_THREADS']='2'
import re,json,polib,ctranslate2,sentencepiece as spm
src=polib.pofile('blocked-draft-input/meadowboard/web/source.po')
out=json.load(open('meadowboard-web-argos-draft.json'))
ids=[i for i,e in enumerate(src) if re.search(r',\s*(?:plural|select|selectordinal|number|date|time)\b',e.msgid)]
segments=[]
def literal(s):
 parts=re.split(r'(#|https?://[^\s]+|%(?:\([^)]+\))?[\d.$+-]*[a-zA-Z])',s)
 result=[]
 for i,p in enumerate(parts):
  if i%2 or not re.search(r'[A-Za-z]',p):result.append(p)
  else:
   n=len(segments);segments.append(p);result.append(('segment',n))
 return result
def close(s,start):
 depth=0
 for i in range(start,len(s)):
  if s[i]=='{':depth+=1
  if s[i]=='}':
   depth-=1
   if depth==0:return i
 raise ValueError('unbalanced braces')
def parse(s):
 res=[];pos=0
 while pos<len(s):
  a=s.find('{',pos)
  if a<0:res.extend(literal(s[pos:]));break
  res.extend(literal(s[pos:a]));b=close(s,a);inside=s[a+1:b]
  m=re.match(r'(\s*[\w.]+\s*,\s*(?:plural|select|selectordinal)\s*,)',inside)
  if not m:res.append(s[a:b+1])
  else:
   res.append('{'+m[1]);q=m.end()
   while q<len(inside):
    v=re.match(r'(\s*(?:=?[\w-]+)\s*)\{',inside[q:])
    if not v:
     if inside[q:].strip():raise ValueError('invalid selector '+inside[q:q+60])
     res.append(inside[q:]);break
    res.append(v[1]+'{');start=q+v.end()-1;end=close(inside,start)
    res.extend(parse(inside[start+1:end]));res.append('}');q=end+1
   res.append('}')
  pos=b+1
 return res
trees={}
for i in ids:
 try:trees[i]=parse(src[i].msgid)
 except ValueError as e:print('parse failed',i,e,flush=True)
model='/home/yeager/.local/share/argos-translate/packages/en_sv'
sp=spm.SentencePieceProcessor(model_file=model+'/sentencepiece.model')
tr=ctranslate2.Translator(model+'/model',device='cpu',inter_threads=1,intra_threads=2)
translated=[]
for a in range(0,len(segments),64):
 batch=segments[a:a+64]
 results=tr.translate_batch([sp.encode(t.strip(),out_type=str) for t in batch],beam_size=2,max_decoding_length=256,replace_unknowns=True)
 for t,r in zip(batch,results):translated.append(t[:len(t)-len(t.lstrip())]+sp.decode(r.hypotheses[0])+t[len(t.rstrip()):])
for i,tree in trees.items():
 out[str(i)]=''.join(translated[x[1]] if isinstance(x,tuple) else x for x in tree)
json.dump(out,open('meadowboard-web-argos-icu-draft.json','w'),ensure_ascii=False,indent=2)
print('processed ICU entries',len(trees),'of',len(ids))
