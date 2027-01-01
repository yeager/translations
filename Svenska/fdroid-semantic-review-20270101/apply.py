from pathlib import Path
import polib,json
root=Path(__file__).resolve().parent
catalogs=root.parent/'fdroid-weblate-po-upload-20270101'
baseline=root.parent/'fdroid-editorial-followup-20270101'
changes=[
 ('website-pages','Our impact is measured not just in apps published',None,'Vårt genomslag mäts inte bara i antalet publicerade appar, utan också i den frihet, det förtroende och de digitala rättigheter vi har bidragit till att skydda.'),
 ('website-posts','User accounts and IDs are a key part','När en användare loggar in talar de tydligt om för tjänsten vilka de är.','När användaren loggar in talar hen tydligt om för tjänsten vem hen är.'),
 ('website-posts','We started out with a custom domain specific language','Vårt språk liknar föga förvånande det populära språket YAML.','Som väntat liknar vårt språk det populära språket YAML.'),
]
ledger=[]
for slug,start,old,after in changes:
 p=catalogs/(slug+'.sv.po'); po=polib.pofile(str(p))
 base=polib.pofile(str(baseline/(slug+'.sv.po')))
 b,=[e for e in base if e.msgid.startswith(start)]
 e,=[e for e in po if e.msgid==b.msgid and e.msgctxt==b.msgctxt]
 if old:
  assert b.msgstr.count(old)==1
  new=b.msgstr.replace(old,after)
 else: new=after
 assert e.msgstr in (b.msgstr,new),start
 ledger.append(dict(component=slug,source=b.msgid,before=b.msgstr,after=new))
 if e.msgstr!=new:
  e.msgstr=new;po.save(str(p))
(root/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
