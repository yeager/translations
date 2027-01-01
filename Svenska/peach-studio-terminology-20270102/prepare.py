import json,pathlib,polib
p=pathlib.Path(__file__).parent
rows=[
 ('catalog','javReleases.emptyHint','Prenumerera på medverkande eller studior för att hitta utgåvor som saknas i samlingen.'),
 ('catalog','membership.create.studio','Ny studio'),
 ('catalog','itemEdit.sourceStudioNameVariant','Varumärkesnamnet standardiserat efter granskning'),
 ('onboarding','guideEntities.studiosBody','Välj ett studiokort för att se studions videor tillsammans. Videorna på profilsidan är fortfarande begränsade till det aktuella biblioteket.'),
 ('onboarding','guideEntities.summary','Upptäck relaterade videor i samlingen genom personer, studior och taggar.'),
 ('settings','favoritesPanel.studios','Studior och varumärken'),
 ('settings','favoriteKinds.studio','Studio och varumärke'),
 ('settings','repairCenter.groups.people','Personer och studior'),
 ('shell','chrome.searchLabel','Sök efter videor, skådespelerskor, studior eller taggar'),
 ('shell','entityMissing.studio','Studion hittades inte'),
 ('manage','reviewQueue.studioLogos','Varumärkeslogotyper'),
 ('manage','stats.missingStudio','Inget varumärke'),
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
