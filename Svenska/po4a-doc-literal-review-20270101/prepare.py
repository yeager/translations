from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
591:('men parenteser måste finnas med','men hakparenteser måste finnas med'),
1013:('Argumentet I<parameters> är en uppsättning av [] (för att ange ett valfritt\nargument) eller {} (för att ange ett obligatoriskt argument).\nDu kan placera ett understreck (_) mellan dessa parenteser','Argumentet I<parameters> består av [] (för ett valfritt\nargument) eller {} (för ett obligatoriskt argument).\nDu kan placera ett understreck (_) inuti hakparenteserna eller klammerparenteserna'),
1420:('utan parenteser','utan vinkelparenteser'),
429:('övergångar med klamrar','övergångar med klammerparenteser'),
}
f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
changes=[]
for i,(a,b) in fix.items():
 e=p[i];assert a in e.msgstr,(i,repr(e.msgstr[:100]))
 v=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,before=e.msgstr,after=v))
 e.msgstr=v;f.append(e)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
