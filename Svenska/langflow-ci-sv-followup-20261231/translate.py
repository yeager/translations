#!/usr/bin/env python3
"""Build a Swedish review draft using the local Argos English–Swedish model."""
import collections,json,os,re
from pathlib import Path
import ctranslate2,sentencepiece
ROOT=Path(__file__).resolve().parent
LOCALES=ROOT.parent/'.langflow-sv-work/src/frontend/src/locales'
en=json.loads((ROOT/'source-en.json').read_text())
sv=json.loads((ROOT/'base-sv.json').read_text())
def flat(d,p=()):
    if isinstance(d,dict):
        for k,v in d.items():yield from flat(v,p+(k,))
    else:yield p,d
a,b=dict(flat(en)),dict(flat(sv))
by=collections.defaultdict(set)
for k in a.keys() & b.keys():
    if isinstance(a[k],str) and isinstance(b[k],str):by[a[k]].add(b[k])
missing=sorted(a.keys()-b.keys())
assert all(isinstance(a[k],str) for k in missing)
reuse={k:next(iter(by[a[k]])) for k in missing if len(by[a[k]])==1}
todo=[k for k in missing if k not in reuse]
model=os.path.expanduser('~/.local/share/argos-translate/packages/en_sv')
sp=sentencepiece.SentencePieceProcessor(model_file=model+'/sentencepiece.model')
tr=ctranslate2.Translator(model+'/model',device='cpu',inter_threads=1,intra_threads=8)
protected=re.compile(r'({{.*?}}|\$\{[^}]+\}|<[^>]+>|`[^`]+`|https?://[^\s]+)',re.S)
def tokens(s):return protected.findall(s)
def translate(xs):
    if not xs:return []
    batches=[sp.encode(x,out_type=str) for x in xs]
    return [sp.decode(r.hypotheses[0]) for r in tr.translate_batch(batches,beam_size=4,max_batch_size=32)]
translated={}
for i in range(0,len(todo),32):
    keys=todo[i:i+32]
    vals=translate([a[k] for k in keys])
    for k,v in zip(keys,vals):
        if tokens(a[k])!=tokens(v) or not v.strip():
            parts=protected.split(a[k])
            slots=[j for j,s in enumerate(parts) if j%2==0 and s.strip()]
            for j,text in zip(slots,translate([parts[j] for j in slots])):parts[j]=text
            v=''.join(parts)
        assert tokens(a[k])==tokens(v),(k,a[k],v)
        translated[k]=v
    print(i+len(keys),'/',len(todo),flush=True)
out={}
ledger=[]
for k,src in a.items():
    v=b.get(k,reuse.get(k,translated.get(k)))
    assert v is not None,k
    d=out
    for part in k[:-1]:d=d.setdefault(part,{})
    d[k[-1]]=v
    if k not in b:ledger.append({'key':'.'.join(k),'source':src,'target':v,'method':'reuse' if k in reuse else 'argos'})
(ROOT/'sv-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
(ROOT/'ledger.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
print('reused',len(reuse),'translated',len(translated),'removed obsolete',len(b.keys()-a.keys()))
