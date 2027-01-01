from pathlib import Path
import json,gzip,requests,time,polib
from fluent.syntax import FluentParser,ast
r=Path(__file__).parent
wanted={
('meet-luft','luft-restart'):'Spara det du arbetar med först. Luft startar efter ungefär en minut, och nästa omstart tar dig tillbaka till Windows.',
('meet-luft','room-confirm-file'):'Windows minskar storleken på sin partition. Därefter kopierar Meet Luft systemet från din ISO-fil. Låt datorn vara ansluten till ström.',
('meet-luft','room-confirm-download'):'Windows minskar storleken på sin partition. Sedan hämtar Meet Luft systemet, ungefär { $size }. Låt datorn vara ansluten till ström och internet.',
('meet-luft','room-places-description'):'Luft kan dela disk med Windows eller använda utrymme som Windows inte använder.',
('meet-luft','stick-erase-confirm'):'Radera och skapa ett Luft-minne',
('meet-luft','check-folder-encrypted-detail'):'Luft kan inte starta från en krypterad disk än. Använd ett USB-minne för att prova Luft i stället.'}
old={(x['area'],x['key']):x for x in json.load(gzip.open(r.parent/'luft-full-quality-20270101/catalog.json.gz','rt'))}
base='https://babblebird.dev/api/projects/lantharos/luft/areas/meet-luft/strings'
params={'lang':'sv','filter':'all'};found={}
while True:
 q=requests.get(base,params=params,timeout=60);q.raise_for_status();d=q.json()
 for row in d['rows']:
  k=('meet-luft',row['key'])
  if k not in wanted:continue
  t=row.get('translation') or {};after='= '+wanted[k]
  assert row['body']==old[k]['source'] and t.get('body')==after and not t.get('stale'),k
  assert not any(isinstance(n,ast.Junk) for n in FluentParser().parse(k[1]+' '+after).body)
  found[k]=dict(area=k[0],key=k[1],source=row['body'],before=old[k]['target'],after=after,verified=True)
 if not d.get('next'):break
 params['after']=d['next'];time.sleep(.4)
assert len(found)==len(wanted)
changes=list(found.values());(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
p=polib.POFile();p.metadata={'Project-Id-Version':'Luft Swedish review','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish','MIME-Version':'1.0','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for c in changes:p.append(polib.POEntry(msgctxt=c['key'],msgid=c['source'][2:],msgstr=c['after'][2:]))
p.save(str(r/'focused.po'));(r/'text.txt').write_text('\n'.join(c['after'][2:] for c in changes)+'\n')
print('Verified',len(changes))
