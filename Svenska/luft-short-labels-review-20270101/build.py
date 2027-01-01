from pathlib import Path
import json,time,requests,polib
from fluent.syntax import FluentParser,ast
r=Path(__file__).parent
wanted={('heft','paper-blank'):'Tom',('quick-settings-and-notifications','quick-settings-battery-full-short'):'Fulladdat'}
old={(x['area'],x['key']):x for x in json.loads((r.parent/'luft-live-queue-20270101/problems.json').read_text())}
changes=[]; verification=[]
for area in sorted({a for a,k in wanted}):
 url='https://babblebird.dev/api/projects/lantharos/luft/areas/'+area+'/strings'
 params={'lang':'sv','filter':'all'}
 while True:
  q=requests.get(url,params=params,timeout=40);q.raise_for_status();d=q.json()
  for row in d['rows']:
   ident=(area,row['key'])
   if ident not in wanted:continue
   t=row.get('translation') or {};before=old[ident]['target'];after='= '+wanted[ident]
   assert row['body']==old[ident]['source'] and t.get('body')==after and not t.get('stale') and t.get('state')=='translated',ident
   assert not any(isinstance(n,ast.Junk) for n in FluentParser().parse(row['key']+' '+after).body)
   changes.append(dict(area=area,key=row['key'],source=row['body'],before=before,after=after))
   verification.append(dict(area=area,key=row['key'],state=t['state'],stale=t.get('stale'),matches=True))
  if not d.get('next'):break
  params['after']=d['next'];time.sleep(.4)
 time.sleep(.4)
assert len(changes)==len(wanted)
p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Language':'sv'}
for c in changes:p.append(polib.POEntry(msgctxt=c['key'],msgid=c['source'][2:],msgstr=c['after'][2:]))
p.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(c['after'][2:] for c in changes)+'\n')
for name,data in [('changes.json',changes),('verification.json',verification)]:
 (r/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
