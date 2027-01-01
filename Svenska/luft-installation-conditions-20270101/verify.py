from pathlib import Path
import gzip,json,requests,time,polib
from fluent.syntax import FluentParser,ast
r=Path(__file__).parent
wanted={
'check-folder-combined-detail':'Luft kan inte starta från LVM eller RAID än. Använd ett USB-minne för att prova Luft i stället.',
'check-folder-filesystem-detail':'Luft startar från diskar med ext4, btrfs eller XFS. Använd ett USB-minne för att prova Luft i stället.',
'stick-volume-in-use':'USB-minnet används fortfarande. Stäng program eller fönster som har filer öppna på USB-minnet och försök igen ({ $error })',
'live-download-not-resumable':'Servern kan inte återuppta hämtningen',
'ready-install-description':'Starta om till installationsprogrammet. Utrymmet på { $size } bredvid Windows väntar redan på det.',
'ready-install-drive-description':'Starta om till installationsprogrammet. Utrymmet på { $size } på { $drive } väntar redan på det.',
'luft-windows-free-description':'Utrymmet på { $size } direkt efter Windows-partitionen används inte. Windows kan ta tillbaka det.'}
old={x['key']:x for x in json.load(gzip.open(r.parent/'luft-full-quality-20270101/catalog.json.gz','rt')) if x['area']=='meet-luft'}
prior={x['key']:x['after'] for x in json.loads((r.parent/'luft-installer-wording-20270101/changes.json').read_text())}
base='https://babblebird.dev/api/projects/lantharos/luft/areas/meet-luft/strings';params={'lang':'sv','filter':'all'};found={};diff=[]
while True:
 q=requests.get(base,params=params,timeout=60);q.raise_for_status();d=q.json()
 for row in d['rows']:
  k=row['key'];t=row.get('translation') or {}
  if k in old and t.get('body')!=old[k]['target']:
   diff.append(k)
   if k in prior:assert t.get('body')==prior[k],k
  if k not in wanted:continue
  after='= '+wanted[k]
  assert row['body']==old[k]['source'] and t.get('body')==after and not t.get('stale'),(k,t.get('body'))
  assert not any(isinstance(n,ast.Junk) for n in FluentParser().parse(k+' '+after).body)
  found[k]=dict(key=k,source=row['body'],before=old[k]['target'],after=after,verified=True)
 if not d.get('next'):break
 params['after']=d['next'];time.sleep(.4)
assert len(found)==len(wanted)
changes=list(found.values())
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'area-diff.json').write_text(json.dumps({'changed':sorted(diff),'unexpected':sorted(set(diff)-set(wanted)-set(prior))},indent=2)+'\n')
p=polib.POFile();p.metadata={'Project-Id-Version':'Luft Swedish review','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish','MIME-Version':'1.0','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for c in changes:p.append(polib.POEntry(msgctxt=c['key'],msgid=c['source'][2:],msgstr=c['after'][2:]))
p.save(str(r/'focused.po'));(r/'text.txt').write_text('\n'.join(c['after'][2:] for c in changes)+'\n')
print('Verified',len(changes),'unexpected',sorted(set(diff)-set(wanted)-set(prior)))
