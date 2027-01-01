from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
337:('Nu har rättningen av stavfelet markerat alla översättningar som fuzzy.','När du rättade stavfelet markerades alla översättningar som osäkra (fuzzy).'),
1145:('att \'<p>" är de enda taggarna','att <p> är den enda taggtypen'),
}
f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
changes=[]
for i,(a,b) in fix.items():
 e=p[i];assert a in e.msgstr,(i,repr(e.msgstr))
 v=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,before=e.msgstr,after=v))
 e.msgstr=v;f.append(e)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
