from pathlib import Path
import polib,json,hashlib
r=Path(__file__).parent
raw=(r/'original.po').read_bytes();p=polib.pofile(raw.decode())
edits={
8:('HUVUDFIL','MASTER_FILE'),
504:('installerbara katalog med FOSS-applikationer (fri och öppen källkod)','katalog över installerbara FOSS-appar (fri programvara med öppen källkod)'),
1026:('SKRIVA DERIVATMODULER','SKAPA HÄRDLEDDA MODULER'),
1146:('nästa PARAGRAF;','next PARAGRAPH;'),
1385:('SKRIVA DERIVATMODULER','SKAPA HÄRDLEDDA MODULER'),
}
f=polib.POFile();f.metadata=dict(p.metadata)
changes=[]
for i,(old,new) in edits.items():
 e=p[i];assert old in e.msgstr,(i,old)
 after=e.msgstr.replace(old,new)
 changes.append(dict(index=i,source=e.msgid,before=e.msgstr,after=after))
 e.msgstr=after;f.append(e)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
(r/'baseline.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
