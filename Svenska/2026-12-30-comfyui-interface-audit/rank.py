import ctypes,functools,hashlib,json,re
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
lib=ctypes.CDLL('libstemmer.so.0d')
lib.sb_stemmer_new.argtypes=[ctypes.c_char_p,ctypes.c_char_p];lib.sb_stemmer_new.restype=ctypes.c_void_p
lib.sb_stemmer_stem.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_int];lib.sb_stemmer_stem.restype=ctypes.c_void_p
lib.sb_stemmer_length.argtypes=[ctypes.c_void_p];lib.sb_stemmer_length.restype=ctypes.c_int
stemmers={l:lib.sb_stemmer_new(l.encode(),b'UTF_8') for l in ['english','swedish']}
@functools.lru_cache(None)
def stem(l,w):
 b=w.encode();s=stemmers[l];ptr=lib.sb_stemmer_stem(s,b,len(b))
 return ctypes.string_at(ptr,lib.sb_stemmer_length(s)).decode()
def tokens(s,l):
 return set(stem(l,w) for w in re.findall(r'[^\W\d_]{3,}',s.lower()) if len(w)<35)
a={f:json.load(open('/tmp/comfy-interface-current/en/'+f+'.json')) for f in ['commands','main','settings']};b={f:json.load(open('/tmp/comfy-interface-current/sv/'+f+'.json')) for f in ['commands','main','settings']}
def flat(x,p=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+(k,))
 else:yield p,x
a=dict(flat(a));b=dict(flat(b));rows=[]
for k,v in a.items():
 t=b.get(k)
 if isinstance(v,str) and isinstance(t,str) and not v.startswith(('@:','http')) and len(v)>45 and len(t)>20:
  rows.append(('.'.join(k),v,t))
E=[tokens(v,'english') for _,v,_ in rows];S=[tokens(t,'swedish') for _,_,t in rows]
def matrix(sets):
 from collections import Counter
 df=Counter(w for row in sets for w in row)
 vocab={w:i for i,w in enumerate(w for w,n in df.items() if 3<=n<=len(sets)*.15)}
 indices=[];indptr=[0]
 for row in sets:
  indices.extend(sorted(vocab[w] for w in row if w in vocab));indptr.append(len(indices))
 return csr_matrix((np.ones(len(indices),dtype=np.float32),indices,indptr),shape=(len(sets),len(vocab))),vocab
X,ev=matrix(E);Y,sv=matrix(S)
fold=np.array([int(hashlib.sha256(v.encode()).hexdigest()[:8],16)%5 for _,v,_ in rows])
scores=[]
for f in range(5):
 train=fold!=f;N=int(train.sum())
 xt=X[train];yt=Y[train]
 co=(xt.T@yt).tocsr()
 de=np.asarray(xt.sum(axis=0)).ravel();ds=np.asarray(yt.sum(axis=0)).ravel()
 for i in np.flatnonzero(fold==f):
  ei=X.indices[X.indptr[i]:X.indptr[i+1]];si=Y.indices[Y.indptr[i]:Y.indptr[i+1]]
  if len(ei)<3 or len(si)<3:continue
  c=co[ei][:,si].toarray()
  pmi=np.maximum(0,np.log((c+.1)*N/(np.maximum(1,de[ei,None])*np.maximum(1,ds[None,si]))))
  pmi*=c/(c+3)
  forward=float(np.mean(np.max(pmi,axis=1)));back=float(np.mean(np.max(pmi,axis=0)))
  score=(forward+back)/2
  scores.append(dict(key=rows[i][0],source=rows[i][1],swedish=rows[i][2],score=round(score,4),en_tokens=len(ei),sv_tokens=len(si)))
scores.sort(key=lambda r:r['score'])
Path('comfyui-sv-interface-audit/ranked.json').write_text(json.dumps(scores,ensure_ascii=False,indent=2)+'\n')
print('Ranked',len(scores),'of',len(rows))
for r in scores[:35]:print(r['score'],r['key'],repr(r['source'][:65]),'=>',repr(r['swedish'][:65]))
