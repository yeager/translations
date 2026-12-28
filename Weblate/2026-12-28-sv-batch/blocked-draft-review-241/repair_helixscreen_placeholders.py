import os
os.environ['OMP_NUM_THREADS']='2'
import json,re,polib,ctranslate2,sentencepiece as spm,pathlib,collections
D=pathlib.Path('.')
src=polib.pofile('blocked-draft-input/helixscreen/helixscreen/source.po')
out=json.load(open('helixscreen-helixscreen-argos-draft.json'))
model='/home/yeager/.local/share/argos-translate/packages/en_sv'
sp=spm.SentencePieceProcessor(model_file=model+'/sentencepiece.model')
tr=ctranslate2.Translator(model+'/model',device='cpu',inter_threads=1,intra_threads=2)
pat=re.compile(r'(<[^>]+>|\{\{[^{}]*\}\}|\{[^{}]*\}|%(?:\([^)]+\))?[\d.$+-]*[a-zA-Z]|\\[nrt]|https?://[^\s<>]+|\n)')
ids=[i for i,e in enumerate(src) if '{}' in e.msgid]
for start in range(0,len(ids),64):
 batch=ids[start:start+64];parts=[pat.split(src[i].msgid) for i in batch]
 chunks=[(j,k,t) for j,p in enumerate(parts) for k,t in enumerate(p) if k%2==0 and t.strip()]
 for a in range(0,len(chunks),64):
  b=chunks[a:a+64]
  res=tr.translate_batch([sp.encode(t.strip(),out_type=str) for _,_,t in b],beam_size=2,max_decoding_length=256,replace_unknowns=True)
  for (j,k,t),r in zip(b,res):parts[j][k]=t[:len(t)-len(t.lstrip())]+sp.decode(r.hypotheses[0])+t[len(t.rstrip()):]
 for i,p in zip(batch,parts):out[str(i)]=''.join(p)
 print(min(start+64,len(ids)),'/',len(ids),flush=True)
ph=lambda s:collections.Counter(re.findall(r'\{\{[^{}]+\}\}|\{[^{}]*\}',s))
bad=[i for i in ids if ph(src[i].msgid)!=ph(out[str(i)])]
print('remaining placeholder issues',len(bad))
json.dump(out,open('helixscreen-helixscreen-argos-protected-draft.json','w'),ensure_ascii=False,indent=2)
