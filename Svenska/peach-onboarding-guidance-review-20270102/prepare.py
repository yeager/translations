import json,pathlib,polib
p=pathlib.Path(__file__).parent
rows=[
 ('onboarding','guideAppMaintenance.backupsBody','Säkerhetskopiera den aktuella databasen nu eller återställ från en säkerhetskopia i listan. Vid återställning sparas en kopia av den aktuella databasen innan den ersätts. Bara huvuddatorn kan återställa säkerhetskopior.'),
 ('onboarding','guideNetwork.accessBody','Ange eller ändra lösenordet för att öppna Peach. Om lösenordsskyddet är avstängt får alla enheter som kan nå Peach direkt åtkomst.'),
 ('onboarding','guideLibrary.mountsBody','Sparade kataloger visar monteringsstatus bredvid sökvägen. Nya kataloger kan sakna status tills de sparats. Om en monterad molnenhet är otillgänglig behöver du montera den igen före genomsökningen.'),
 ('onboarding','guideLibrary.pathMappingBody','Mappar sökvägar i källaviseringar till sökvägar i mediekatalogen som Peach kan nå.'),
 ('onboarding','guidePopover.entryMissing','Det här elementet visas inte på sidan. Det kanske saknar innehåll, kräver behörighet eller håller fortfarande på att läsas in. Hoppa över och återkom senare.'),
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
