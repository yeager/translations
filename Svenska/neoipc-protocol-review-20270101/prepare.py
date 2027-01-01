from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
1:'Licensiering och källangivelse',
41:('de mest privata uppgifterna om en människa','de mest integritetskänsliga uppgifterna om en människa'),
45:('enskilda deltagande sjukhus identitet','identiteten hos enskilda deltagande sjukhus'),
46:'När du publicerar data på egen hand eller som del av ett regionalt nätverk bör du noga överväga vilka följder det kan få att ta med information på sjukhusnivå och göra det i nära samråd med dina intressenter.',
58:('att ge giltiga uppgifter om hur ofta','att ge ett tillförlitligt underlag för att bedöma hur ofta'),
}
f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
changes=[]
for i,v in fix.items():
 e=p[i];assert e.msgstr and not e.msgid_plural
 if isinstance(v,tuple):
  assert v[0] in e.msgstr;v=e.msgstr.replace(*v)
 changes.append(dict(source=e.msgid,before=e.msgstr,after=v))
 e.msgstr=v;f.append(e)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
