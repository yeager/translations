import json,pathlib,polib
p=pathlib.Path(__file__).parent
rows=[
 ('settings','aiLibrary.nas.approveHelp','Klistra bara in en parkopplingskod som du själv har skapat på Peachs inställningssida på den avsedda NAS-enheten. När du godkänner koden ersätts den tidigare webbläsaren för administration.'),
 ('settings','aiLibrary.nas.openPair','Öppna parkoppling på NAS-enheten'),
 ('settings','aiLibrary.nas.pairCode','Parkopplingskod för NAS-åtkomst'),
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
