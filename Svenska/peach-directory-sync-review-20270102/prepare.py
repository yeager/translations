import json,pathlib,polib
p=pathlib.Path(__file__).parent
rows=[
 ('catalog','detailSource.syncDeletionsTip','Kontrollera katalogen. Poster för filer som raderats från disken flyttas till Peachs papperskorg. Poster med din aktivitet markeras som saknade.'),
 ('catalog','rosterActions.deleteDescription.trash','Radera profilerna och flytta deras videoposter i samlingen till papperskorgen. Mediefilerna behålls. Videorna kan återställas från papperskorgen.'),
 ('shell','sourceTools.reattached','Din aktivitet för {{count, number}} objekt flyttades till en annan version i biblioteket.'),
 ('shell','sourceTools.vanished','Behöll din aktivitet och markerade {{count, number}} objekt som saknade.'),
 ('shell','sourceTools.unreadable','{{count, number}} objekt i katalogen kan inte läsas just nu. Inget ändrades.'),
]

def parent(d,k):
 a=k.split('.')
 for x in a[:-1]:d=d[x]
 return d,a[-1]
changes=[];po=polib.POFile()
po.metadata={'Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','Language':'sv'}
for c,k,after in rows:
 en=json.loads((p/f'{c}.en.json').read_text());sv=json.loads((p/f'{c}.sv.json').read_text())
 d,n=parent(sv,k);s,m=parent(en,k)
 source=s.get(m,s.get(m+"_other",s.get(m+"_one")))
 assert source is not None, k
 changes.append(dict(component=c,key=k,source=source,before=d[n],after=after))
 po.append(polib.POEntry(msgctxt=c+':'+k,msgid=source,msgstr=after))
po.save(str(p/'focused.po'))
(p/'focused.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
