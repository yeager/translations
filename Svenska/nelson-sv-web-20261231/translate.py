import os,json,re,collections
from pathlib import Path
import ctranslate2,sentencepiece
r=Path(__file__).parent
src=json.loads((r/'source.json').read_text())
model=os.path.expanduser('~/.local/share/argos-translate/packages/en_sv')
sp=sentencepiece.SentencePieceProcessor(model_file=model+'/sentencepiece.model')
tr=ctranslate2.Translator(model+'/model',device='cpu',inter_threads=1,intra_threads=8)
protected=re.compile(r'%(?:\d+\$)?[-+#0 \'\u0020]*\d*(?:\.\d+)?(?:hh|ll|[hlLjzt])?[a-zA-Z%]|\{[^{}]*\}|https?://[^\s]+|\\[nrt]|\n|\t')
cache={}
def batch(ss):
 if not ss:return []
 return [sp.decode(x.hypotheses[0]) for x in tr.translate_batch([sp.encode(s,out_type=str) for s in ss],beam_size=4,max_batch_size=32)]
def prepare(s):
 a=re.match(r'^\s*',s).group();b=re.search(r'\s*$',s).group()
 core=s[len(a):len(s)-len(b) if b else len(s)]
 return a,core,b
# Translate complete messages with protected format markers. Fall back to
# translating only text spans when the model alters a marker.
out={}; methods=collections.Counter()
keys=list(src)
for i in range(0,len(keys),32):
 pending=[];meta=[]
 for k in keys[i:i+32]:
  a,c,b=prepare(k);tokens=protected.findall(c)
  if not c or not re.search(r'[A-Za-z]{2}',protected.sub('',c)):
   out[k]=k;methods['literal']+=1;continue
  j=iter(range(len(tokens)))
  masked=protected.sub(lambda m:'ZXQPH'+str(next(j))+'QXZ',c)
  pending.append(masked);meta.append((k,a,c,b,tokens))
 for (k,a,c,b,tokens),v in zip(meta,batch(pending)):
  markers=re.findall(r'ZXQPH\d+QXZ',v)
  expected=['ZXQPH'+str(j)+'QXZ' for j in range(len(tokens))]
  if markers==expected and v.strip():
   for mark,tok in zip(expected,tokens):v=v.replace(mark,tok)
   methods['whole']+=1
  else:
   parts=protected.split(c);toks=protected.findall(c)
   slots=[j for j in range(0,len(parts),2) if re.search(r'[A-Za-z]{2}',parts[j])]
   for j,txt in zip(slots,batch([parts[j] for j in slots])):parts[j]=txt
   v=''.join(p+(toks[j] if j<len(toks) else '') for j,p in enumerate(parts))
   methods['spans']+=1
  out[k]=a+v.strip()+b
 if i%320==0:print(i+len(meta),'/',len(keys),flush=True)
for k,v in out.items():
 assert collections.Counter(protected.findall(k))==collections.Counter(protected.findall(v)),(k,v)
(r/'sv-draft.json').write_text(json.dumps({k:out[k] for k in src},ensure_ascii=False,indent=2)+'\n')
print(dict(methods),flush=True)
