from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
500:('återställt lösenordet i förväg','återställt lösenordet i förebyggande syfte'),
1195:'Ange en av återställningskoderna här för att bekräfta att du har sparat dem på ett säkert ställe ifall du förlorar din 2FA-enhet.',
1197:('<strong>Glömde du att spara återställningskoderna säkert?</strong>','<strong>Glömde du att förvara återställningskoderna på ett säkert ställe?</strong>'),
1208:'Kontrollera att du har förvarat dem på ett säkert ställe innan du fortsätter.',
}
f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
changes=[]
for i,v in fix.items():
 e=p[i];assert e.msgstr and not e.msgid_plural
 if isinstance(v,tuple):
  assert v[0] in e.msgstr;v=e.msgstr.replace(*v)
 changes.append({'source':e.msgid,'before':e.msgstr,'after':v})
 e.msgstr=v;f.append(e)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
