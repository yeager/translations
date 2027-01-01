from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
' dominant':None
}
fix={
' Dominant 7':'Dominantseptimackord',
' Dominant 7 sus4':'Dominantseptimackord med sus4',
' Dominant 7 flat 5':'Dominantseptimackord med sänkt kvint',
' Dominant 9':'Dominantnonackord',
' Dominant 7 sharp 11':'Dominantseptimackord med höjd undecima',
' Dominant 13':'Dominanttredecimackord',
' Dominant 7 flat 9':'Dominantseptimackord med sänkt nona',
' Dominant 7 flat 13':'Dominantseptimackord med sänkt tredecima',
' Dominant 7 sharp 9':'Dominantseptimackord med höjd nona',
}
fix={k.strip():v for k,v in fix.items()}
f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
changes=[]
for e in p:
 if e.msgctxt=='Musical chord' and e.msgid in fix:
  v=fix[e.msgid]; assert v!=e.msgstr
  changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=v))
  e.msgstr=v;f.append(e)
assert len(changes)==len(fix)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
