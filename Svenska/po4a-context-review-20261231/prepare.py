import pathlib,polib,json,hashlib
r=pathlib.Path(__file__).resolve().parent
raw=(r/'original.po').read_bytes();p=polib.pofile(raw.decode())
ledger=[]
rules=[
 ('FUNCTIONS YOUR PARSER SHOULD OVERRIDE','ÖVERSKRIVA','ÅSIDOSÄTTA'),
 ('Another simple step is to override the function','överskriva funktionen','åsidosätta funktionen'),
 ('boolean indicating whether we can consider that whitespaces in string are not important. If yes, the function canonizes the string before looking for a translation, and wraps the result.','sluter in resultatet','radbryter resultatet'),
 ('boolean indicating whether we can consider that whitespaces in string are not important. If yes, the function canonizes the string before looking for a translation or extracting it, and wraps the translation.','sluter in översättningen','radbryter översättningen'),
 ('Canonicalizes the string to translate, considering that whitespaces are not important, and wraps the translated document.','slår in det översatta dokumentet','radbryter det översatta dokumentet'),
]
for prefix,old,new in rules:
 es=[e for e in p if not e.obsolete and e.msgid.startswith(prefix)]
 assert len(es)==1,(prefix,len(es))
 e=es[0];assert old in e.msgstr and not e.fuzzy,(prefix,e.msgstr)
 before=e.msgstr;e.msgstr=before.replace(old,new)
 ledger.append(dict(source=e.msgid,before=before,after=e.msgstr))
(r/'submitted.po').write_text(str(p))
(r/'baseline.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
(r/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in ledger)+'\n')
q=polib.POFile()
for e in p:
 if not e.obsolete and e.msgid in {x['source'] for x in ledger}:q.append(e)
q.save(str(r/'catalog.po'))
