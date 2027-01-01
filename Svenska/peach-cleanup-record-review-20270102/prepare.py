import json,pathlib,polib
p=pathlib.Path(__file__).parent
rows=[
 ('manage','taskLinks.resourceSync','Visa lagringssynkronisering'),
 ('cleanup','resourceSync.purgeHint','Poster för filer som inte längre finns på disken, även poster i papperskorgen'),
 ('cleanup','resourceSync.toPurge','Poster att radera permanent'),
 ('cleanup','resourceSync.toVanish','Markeras som saknade'),
 ('cleanup','resourceSync.vanishHint','Poster med aktivitet som behålls'),
 ('cleanup','orphans.recordBetterVersion','Önskar en bättre version'),
 ('cleanup','performerDelete.deleteVideosForRow','Radera alla videor för den här skådespelerskan'),
 ('cleanup','resourceSync.statusLoading','Läser in status för lagringssynkroniseringen'),
 ('cleanup','tools.resourceSync','Lagringssynkronisering'),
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
 changes.append(dict(component=c,key=k,source=s[m],before=d[n],after=after))
 po.append(polib.POEntry(msgctxt=c+':'+k,msgid=s[m],msgstr=after))
po.save(str(p/'focused.po'))
(p/'focused.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
