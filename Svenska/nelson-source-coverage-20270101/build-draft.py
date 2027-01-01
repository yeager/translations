from pathlib import Path
import json,re,os,collections
import ctranslate2,sentencepiece
p=Path(__file__).parent
base=p.parent
model=Path.home()/'.local/share/argos-translate/packages/en_sv'
sp=sentencepiece.SentencePieceProcessor(model_file=str(model/'sentencepiece.model'))
tr=ctranslate2.Translator(str(model/'model'),device='cpu',inter_threads=1,intra_threads=8)
protected=re.compile(r"%(?:\d+\$)?[-+#0']*\d*(?:\.\d+)?(?:hh|ll|[hlLjzt])?[a-zA-Z%]|%\d+|\{[^{}]*\}|https?://[^\s]+|<[^<>]+>|\\[nrt]|\n|\t")
def tokens(s):
 return collections.Counter(m.group() for m in protected.finditer(s) if not (m.group().startswith('% ') and m.start()>0 and s[m.start()-1].isdigit()))
def batch(ss):
 if not ss:return []
 return [sp.decode(x.hypotheses[0]) for x in tr.translate_batch([sp.encode(s,out_type=str) for s in ss],beam_size=4,max_batch_size=32)]
reuse=json.loads((base/'nelson-sv-web-20261231/sv-refined.json').read_text())
files={f.name:json.loads(f.read_text()) for f in p.glob('*en_US.json')}
keys=sorted({v or k for f in files.values() for k,v in f.items()})
checkpoint=p/'translations.json'
cache=json.loads(checkpoint.read_text()) if checkpoint.exists() else {}
methods=json.loads((p/'methods.json').read_text()) if (p/'methods.json').exists() else {}
for k in keys:
 if k in reuse and tokens(k)==tokens(reuse[k]):cache[k]=reuse[k];methods[k]='reused-local-draft'
todo=[k for k in keys if k not in cache]
print('Unique',len(keys),'remaining',len(todo),flush=True)
for i in range(0,len(todo),32):
 pending=[];meta=[]
 for k in todo[i:i+32]:
  pre=re.match(r'^\s*',k).group();post=re.search(r'\s*$',k).group()
  core=k[len(pre):len(k)-len(post) if post else len(k)]
  if not re.search(r'[A-Za-z]{2}',protected.sub('',core)):
   cache[k]=k;methods[k]='literal';continue
  ts=[m.group() for m in protected.finditer(core)]
  it=iter(range(len(ts)))
  masked=protected.sub(lambda m:'ZXQPH'+str(next(it))+'QXZ',core)
  pending.append(masked);meta.append((k,pre,post,core,ts))
 for (k,pre,post,core,ts),v in zip(meta,batch(pending)):
  markers=re.findall(r'ZXQPH\d+QXZ',v);expected=['ZXQPH'+str(j)+'QXZ' for j in range(len(ts))]
  if markers==expected and v.strip():
   for mark,tok in zip(expected,ts):v=v.replace(mark,tok)
  else:
   parts=protected.split(core)
   slots=[j for j in range(0,len(parts),2) if re.search(r'[A-Za-z]{2}',parts[j])]
   for j,txt in zip(slots,batch([parts[j] for j in slots])):parts[j]=txt
   v=''.join(part+(ts[j] if j<len(ts) else '') for j,part in enumerate(parts))
  v=pre+v.strip()+post
  if tokens(k)!=tokens(v) or not v.strip():
   v=k;methods[k]='untranslated-format-review'
  else:methods[k]='machine-review-required'
  cache[k]=v
 if i%320==0 or i+32>=len(todo):
  checkpoint.write_text(json.dumps(cache,ensure_ascii=False,indent=2)+'\n')
  (p/'methods.json').write_text(json.dumps(methods,ensure_ascii=False,indent=2)+'\n')
  print(min(i+32,len(todo)),'/',len(todo),flush=True)
overrides=json.loads((p/'reviewed-overrides.json').read_text())
for k,v in overrides.items():
 assert k in cache and tokens(k)==tokens(v),(k,v,tokens(k),tokens(v))
 cache[k]=v;methods[k]='reviewed-override'
checkpoint.write_text(json.dumps(cache,ensure_ascii=False,indent=2)+'\n')
(p/'methods.json').write_text(json.dumps(methods,ensure_ascii=False,indent=2)+'\n')
for name,source in files.items():
 out={k:cache[v or k] for k,v in source.items()}
 assert out.keys()==source.keys()
 assert all(tokens(v or k)==tokens(out[k]) for k,v in source.items())
 dest=name.replace('en_US','sv_SE')
 (p/dest).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Built',len(files),'keyed drafts',collections.Counter(methods.values()),flush=True)
