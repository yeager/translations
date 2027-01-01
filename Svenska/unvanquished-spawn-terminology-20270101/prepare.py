from pathlib import Path
import polib,json,hashlib
r=Path(__file__).resolve().parent
raw=(r/'original.po').read_bytes()
assert hashlib.sha256(raw).hexdigest()==(r/'baseline.sha256').read_text().strip()
p=polib.pofile(raw.decode()); ledger=[]
changes={
 'There are no spawns remaining':('Inga återkomstplatser återstår','Inga återkomstpunkter återstår'),
 'There is %d spawn remaining':({0:'Det finns %d startpunkt kvar',1:'Det finns %d startpunkter kvar'},{0:'Det finns %d återkomstpunkt kvar',1:'Det finns %d återkomstpunkter kvar'})
}
for source,(before,after) in changes.items():
 e,=[e for e in p if not e.obsolete and e.msgid==source]
 current=dict(e.msgstr_plural) if e.msgid_plural else e.msgstr
 assert current==before,(source,current)
 if e.msgid_plural:e.msgstr_plural=after
 else:e.msgstr=after
 ledger.append(dict(source=source,before=before,after=after))
p.save(str(r/'submitted.po'))
(r/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
focused=polib.POFile();focused.metadata=p.metadata
for e in p:
 if e.msgid in changes:focused.append(e)
focused.save(str(r/'focused.po'))
(r/'text.txt').write_text('\n'.join(v for e in focused for v in (list(e.msgstr_plural.values()) if e.msgid_plural else [e.msgstr]))+'\n')
