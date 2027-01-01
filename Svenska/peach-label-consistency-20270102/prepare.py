import json,pathlib,polib
p=pathlib.Path(__file__).parent
rows=[
 ('catalog','javReleases.filterByLabel','Filtrera efter varumärke'),
 ('manage','diagnosticsExport.fetchLogHint','Exporterar metadata, värden från varje källa samt krediteringar för medverkande, varumärken och serier för att underlätta felsökning av hämtningsfel.'),
 ('manage','sourceSettings.stashDbHint','Konfigurera StashDB för att hitta västerländska scener från olika varumärken. Förfrågningarna skickar bara den text som behövs för att identifiera en scen.'),
 ('manage','stats.hasLabel','Har varumärke'),
 ('onboarding','guideBasics.searchBody','Ange en titel, kod, medverkande, varumärke eller tagg. Resultaten kommer från redan importerade videor.'),
 ('onboarding','guideJav.libraryBody','Hitta importerade videor efter kod, medverkande och varumärke och välj officiella omslag eller förhandsbilder.'),
 ('onboarding','guideJav.onlineBody','Hitta videor efter utgivningsdatum, medverkande, varumärke eller tagg. I listvyn använder du rubrikerna för att filtrera och ändra kolumnbredder. Klicka på antalet medverkande för att visa hela listan.'),
 ('onboarding','guideJav.releasesBody','Se nya utgåvor från dina prenumerationer som ännu inte finns i samlingen. Filtrera efter medverkande, varumärke eller tagg och välj kort- eller listvy.'),
 ('settings','preferencesPanel.homeTiers','Visa profilbilder för skådespelerskor och varumärken på startsidan'),
 ('shell','sourceLink.labelPage','Sida för varumärket {{name}}'),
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
