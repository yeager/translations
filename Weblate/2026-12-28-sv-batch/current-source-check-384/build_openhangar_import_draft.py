import json,polib
m=json.load(open('blocked-draft-input/openhangar/openhangar/manifest.json'))
src=polib.pofile('openhangar-format-checked-fuzzy.po')
pot=polib.pofile('/tmp/openhangar-current-sv-20261229.pot')
key=lambda e:(e.msgctxt or None,e.msgid,e.msgid_plural or '')
live={key(e):e for e in pot}
out=polib.POFile();out.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
seen=set()
for i,e in enumerate(src):
 row=m[i]
 assert row['source'][0]==e.msgid
 n=polib.POEntry(msgctxt=row['context'] or None,msgid=e.msgid,msgid_plural=e.msgid_plural,flags=['fuzzy'])
 if e.msgid_plural:n.msgstr_plural=dict(e.msgstr_plural)
 else:n.msgstr=e.msgstr
 assert key(n) not in seen;seen.add(key(n));out.append(n)
out.save('openhangar-web-actual-context-draft.po')
current=polib.POFile();current.metadata=out.metadata
for e in out:
 if key(e) in live:
  e.flags=list(dict.fromkeys(['fuzzy']+live[key(e)].flags))
  current.append(e)
current.save('openhangar-upstream-current-draft.po')
print('Weblate',len(out),'upstream',len(live),'matched',len(current),'web_only',len(out)-len(current),'upstream_missing',len(set(live)-seen))
assert len(current)==len(live)
