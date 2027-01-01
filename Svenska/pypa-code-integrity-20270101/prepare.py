from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
433:'Vissa projekt kan behöva publicera versionsinformation för externa API:er vars version skiljer sig från modulens egen. Sådana projekt bör definiera egna sätt att hämta den relevanta informationen under körning. Standardbibliotekets modul :mod:`ssl` erbjuder till exempel flera sätt att hämta versionen av det underliggande OpenSSL-biblioteket::',
961:('till skillnad från i pip som bara hanterar Python-paket','till skillnad från pip, som bara hanterar Python-paket'),
1209:('språket som tillägget skrivits i','språket som det binära tillägget skrivits i'),
3268:'När en fil med namnet ``pyproject.toml`` saknas förväntas byggverktyg som standard följa inställningarna i exemplet ovan.',
}
changes=[];f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
for i,v in fix.items():
 e=p[i];assert e.msgstr and 'read-only' not in e.flags
 if isinstance(v,tuple):
  assert v[0] in e.msgstr;after=e.msgstr.replace(*v)
 else:after=v
 changes.append(dict(index=i,source=e.msgid,before=e.msgstr,after=after))
 e.msgstr=after;f.append(e)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
