import json,re,yaml,polib
from pathlib import Path
D=Path(__file__).parent
load=lambda f:json.loads((D/f).read_text())
src=load('source-rows.json');old={int(x['stringId']):x for x in load('target-rows-before.json')};tr={int(k):v for k,v in load('translations.json').items()};up=yaml.safe_load((D/'source-dev.yml').read_text())['en'];raw=(D/'target-sv.yml').read_text();root=yaml.compose(raw);edits=[];records=[]
def path(s):return s['context'].replace('root -> ','').split(' -> ')
def node(parts):
 n=root
 for p in parts:n=next(v for k,v in n.value if k.value==p)
 return n
def sig(t):return sorted(re.findall(r'%\{[^}]+\}',t)),sorted(re.findall(r'</?[A-Za-z][^>]*>',t)),sorted(u.rstrip('.,') for u in re.findall(r'https?://[^\s)]+',t)),t.count('\n'),len(re.findall(r'&(?:amp|lt|gt|quot|apos|#\d+);',t))
assert set(tr)=={int(s['id']) for s in src if s.get('isHidden') is False and int(s['id']) not in old}
for s in src:
 sid=int(s['id'])
 if sid not in tr:continue
 p=path(s);v=up
 for k in p:v=v[k]
 assert (v==s['text'] if isinstance(v,dict) else v.rstrip('\n')==s['text'].rstrip('\n')),sid
 target=tr[sid];source=s['text']
 if isinstance(source,dict):
  assert set(source)==set(target)
  for k in source:assert sig(source[k])==sig(target[k]),sid
 else:assert sig(source)==sig(target),sid
 n=node(['sv']+p);value=json.dumps(target,ensure_ascii=False,separators=(',',':'));end=n.end_mark.index
 if isinstance(n,yaml.MappingNode):end=n.value[-1][1].end_mark.index
 elif n.style in ('|','>'):
  line=raw.rfind('\n',0,end)+1;value+='\n'+raw[line:end]
 edits.append((n.start_mark.index,end,value));records.append({'stringId':sid,'identifier':s['identifier'],'source':source,'translation':target})
for a,b,v in sorted(edits,reverse=True):raw=raw[:a]+v+raw[b:]
(D/'reviewed-full-sv.yml').write_text(raw);yaml.safe_load(raw)
(D/'reviewed-changes.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
p=polib.POFile();p.metadata={'Project-Id-Version':'OpenProject dev','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-20 08:00+0000','Last-Translator':'Localization review','Language-Team':'Swedish','MIME-Version':'1.0','Content-Transfer-Encoding':'8bit'}
for r in records:
 s=r['source'];v=r['translation'];e=polib.POEntry(msgctxt=r['identifier'])
 if isinstance(s,dict):e.msgid=s['one'];e.msgid_plural=s['other'];e.msgstr_plural={0:v['one'],1:v['other']}
 else:e.msgid=s;e.msgstr=v
 p.append(e)
p.save(str(D/'reviewed-delta.po'))
print('Validated',len(records),'strings')
