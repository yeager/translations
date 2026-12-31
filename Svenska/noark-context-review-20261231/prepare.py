import pathlib,polib,json,hashlib
r=pathlib.Path(__file__).resolve().parent
raw=(r/'original.po').read_bytes();p=polib.pofile(raw.decode())
es=[e for e in p if not e.obsolete and e.msgid.startswith('Endringene er såpass store') and 'ikke en ny Noark' in e.msgid]
assert len(es)==1
e=es[0];assert not e.fuzzy
before=e.msgstr
old='Det rör sig alltså om en omskrivning av Noark 5.'
new='Det rör sig alltså inte om en ny Noark, utan om en omskrivning av Noark 5.'
assert before.endswith(old)
e.msgstr=before[:-len(old)]+new
(r/'submitted.po').write_text(str(p))
(r/'catalog.po').write_text(str(p))
(r/'baseline.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
(r/'changes.json').write_text(json.dumps([dict(source=e.msgid,before=before,after=e.msgstr)],ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text(e.msgstr+'\n')
