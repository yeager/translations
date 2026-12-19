import json,re,yaml,polib
from pathlib import Path
D=Path(__file__).parent
sources=json.loads((D/'source-rows.json').read_text());targets=json.loads((D/'target-rows-after.json').read_text());projection=json.loads((D/'active-api-projection-after.json').read_text());review=json.loads((D/'reviewed-changes.json').read_text());
raw=(D/'target-sv.yml').read_text();root=yaml.compose(raw);reviewby={int(x['stringId']):x['translation'] for x in review}
def node(parts):
 n=root
 for p in ('sv',)+tuple(parts):n=next(v for k,v in n.value if k.value==p)
 return n
def patch(n,v):
 text=json.dumps(v,ensure_ascii=False,separators=(',',':'))
 if isinstance(n,yaml.MappingNode):return n.start_mark.index,n.value[-1][1].end_mark.index,text
 if n.style in ('|','>'):
  line=raw.rfind('\n',0,n.end_mark.index)+1;indent=raw[line:n.end_mark.index];return n.start_mark.index,n.end_mark.index,text+'\n'+indent
 return n.start_mark.index,n.end_mark.index,text
def formmap(x):return {p['pluralForm']:p['text'] for p in x.get('plurals',[])} if x.get('plurals') else x['text']
tby={int(x['stringId']):x for x in targets};changes=[];expected={}
for s in sources:
 if s.get('isHidden') is not False:continue
 sid=int(s['id']);v=reviewby[sid] if sid in reviewby else formmap(tby[sid]);expected[str(sid)]=v
 key=s['context'].replace('root -> ','').replace(' -> ','.').split('.')
 changes.append(patch(node(key),v))
for a,b,v in sorted(changes,reverse=True):raw=raw[:a]+v+raw[b:]
(D/'server-effective-after.yml').write_text(raw)
loaded=yaml.safe_load(raw)['sv'];mismatch=[]
for s in sources:
 if s.get('isHidden') is not False:continue
 obj=loaded
 for part in s['context'].replace('root -> ','').split(' -> '):obj=obj[part]
 api=projection[str(s['id'])]
 norm=lambda x:{k:(v.rstrip('\n') if isinstance(v,str) else v) for k,v in x.items()} if isinstance(x,dict) else x.rstrip('\n') if isinstance(x,str) else x
 if norm(obj)!=norm(api):mismatch.append({'stringId':s['id'],'identifier':s['identifier'],'yaml':obj,'api':api})
assert not mismatch,mismatch[:5]
# Build API-only visible PO for independent final validation.
header=['msgid ""','msgstr ""']
for line in ['Project-Id-Version: OpenProject / Costs (dev)','PO-Revision-Date: 2026-12-19 21:20+0000','Language-Team: Swedish','Last-Translator: OpenAI localization review','Language: sv','MIME-Version: 1.0','Content-Type: text/plain; charset=UTF-8','Content-Transfer-Encoding: 8bit','Plural-Forms: nplurals=2; plural=(n != 1);']:header.append(json.dumps(line+'\n',ensure_ascii=False))
po=[]
for s in sources:
 if s.get('isHidden') is not False:continue
 src=s['text'];tr=projection[str(s['id'])];lines=[f"#: {s['identifier']}",f"msgctxt {json.dumps(s['identifier'],ensure_ascii=False)}"]
 if isinstance(src,dict):lines += [f"msgid {json.dumps(src['one'],ensure_ascii=False)}",f"msgid_plural {json.dumps(src['other'],ensure_ascii=False)}",f"msgstr[0] {json.dumps(tr['one'],ensure_ascii=False)}",f"msgstr[1] {json.dumps(tr['other'],ensure_ascii=False)}"]
 else:lines += [f"msgid {json.dumps(src,ensure_ascii=False)}",f"msgstr {json.dumps(tr,ensure_ascii=False)}"]
 po.append('\n'.join(lines))
(D/'server-effective-visible.po').write_text('\n'.join(header)+'\n\n'+'\n\n'.join(po)+'\n')
(D/'server-effective-projection-check.json').write_text(json.dumps({'activeVisibleStrings':len(expected),'verifiedAgainstServerApiProjection':True,'exactApiValues':True,'mismatches':mismatch},ensure_ascii=False,indent=2)+'\n')
# Local diff summary and exact source/projection guard.
assert len(review)==8 and len(polib.pofile(str(D/'reviewed-delta.po')))==9
print(json.dumps({'activeVisibleStrings':len(expected),'serverProjectionExact':True,'newStrings':len(review),'mismatches':len(mismatch)},indent=2))
