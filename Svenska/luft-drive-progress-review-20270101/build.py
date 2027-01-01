from pathlib import Path
import json,time,requests,polib
from fluent.syntax import FluentParser,ast
r=Path(__file__).parent
wanted={
'settings-encryption-drive-encrypting':'Krypterar en disk ({ $percent })',
'settings-encryption-drive-encrypting-paused':'Kryptering av en disk pausad vid { $percent }',
'settings-encryption-drive-decrypting':'Dekrypterar en disk ({ $percent })',
'settings-encryption-drive-decrypting-paused':'Dekryptering av en disk pausad vid { $percent }'}
old={x['key']:x for x in json.loads((r.parent/'luft-live-source-audit-20270101/babblebird.json.gz').read_text())} if False else {}
import gzip
with gzip.open(r.parent/'luft-live-source-audit-20270101/babblebird.json.gz','rt') as f:
 old={x['key']:x for x in json.load(f) if x['area']=='settings-protection'}
url='https://babblebird.dev/api/projects/lantharos/luft/areas/settings-protection/strings'
params={'lang':'sv','filter':'all'};changes=[]
while True:
 q=requests.get(url,params=params,timeout=40);q.raise_for_status();d=q.json()
 for row in d['rows']:
  k=row['key']
  if k not in wanted:continue
  t=row.get('translation') or {};after='= '+wanted[k]
  assert row['body']==old[k]['body'] and t.get('body')==after and not t.get('stale') and t.get('state')=='translated',k
  assert not any(isinstance(n,ast.Junk) for n in FluentParser().parse(k+' '+after).body)
  assert '{ $percent }' in after
  changes.append(dict(key=k,source=row['body'],before=old[k]['translation']['body'],after=after,verified=True))
 if not d.get('next'):break
 params['after']=d['next'];time.sleep(.4)
assert len(changes)==4
p=polib.POFile();p.metadata={'Project-Id-Version':'Luft','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for c in changes:p.append(polib.POEntry(msgctxt=c['key'],msgid=c['source'][2:],msgstr=c['after'][2:]))
p.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(c['after'][2:] for c in changes)+'\n')
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Verified',len(changes))
