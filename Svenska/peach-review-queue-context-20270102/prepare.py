import json,pathlib,polib
p=pathlib.Path(__file__).parent
rows=[
 ('manage','reviewQueue.creatorTags','Taggar för skapares videor'),
 ('navigation','reviewCategories.creatorTags','Taggar för skapares videor'),
 ('manage','reviewQueue.westernIdentity','Matchning av identiteter för västerländska skapare'),
 ('navigation','reviewCategories.westernIdentities','Matchning av identiteter för västerländska skapare'),
 ('manage','reviewQueue.videoEndcards','Underlag från videons början och slut'),
 ('navigation','reviewCategories.endCardEvidence','Underlag från videons början och slut'),
 ('manage','reviewQueue.ignoredStatusNotFound','Statusen Ignorerade hittades inte. Uppdatera sidan eller huvuddatorn.'),
 ('manage','reviewQueue.laterStatusNotFound','Statusen Senare hittades inte. Uppdatera sidan eller huvuddatorn.'),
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
