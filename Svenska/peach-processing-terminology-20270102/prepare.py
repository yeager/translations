import json,pathlib,polib
p=pathlib.Path(__file__).parent
rows=[
 ('manage','completionPrompt.allMetered','Videor i omgången som saknar förhandsvisning: {{count, number}}. Alla finns i kataloger med datasparläge, så synkroniseringen extraherar inga bildrutor. {{tail}}'),
 ('manage','completionPrompt.meteredTitle','Läs från kataloger med datasparläge'),
 ('manage','completionPrompt.someMetered','Videor i omgången utan förhandsvisning: {{count, number}}. Av dessa finns {{metered, number}} i kataloger med datasparläge. {{tail}}'),
 ('manage','syncMenu.previewsOnlyHint','Skapar förhandsvisningar för importerade videor och hoppar över kataloger med datasparläge'),
 ('manage','syncMenu.workPreviews','Fyller i förhandsvisningar för importerade videor och hoppar över kataloger med datasparläge'),
 ('manage','syncPrompt.scopePreviews','Importerade videor (kataloger med datasparläge hoppas över)'),
 ('manage','taskControls.cancelFollowupsTitle','Avbryt alla följduppgifter för ”{{task}}”'),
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
