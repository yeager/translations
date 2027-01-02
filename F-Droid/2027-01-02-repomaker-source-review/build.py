from pathlib import Path
import polib,json,collections,re
p=Path(__file__).parent
old=polib.pofile(str(p/'prior-django.sv.po'))
source=polib.pofile(str(p/'source-django.po'))
oldidx={(e.msgctxt,e.msgid,e.msgid_plural):e for e in old}
def key(e):return (e.msgctxt,e.msgid,e.msgid_plural)
added=sorted((key(e) for e in source if key(e) not in oldidx),key=str)
translations=(p/'new-sv.txt').read_text().splitlines()
assert len(added)==len(translations)==71
new=dict(zip(added,translations))
focus=polib.POFile();focus.metadata=old.metadata.copy()
source.metadata=old.metadata.copy()
for e in source:
 k=key(e)
 if k in oldidx:
  o=oldidx[k];e.msgstr=o.msgstr;e.msgstr_plural=dict(o.msgstr_plural)
 else:
  assert not e.msgid_plural
  e.msgstr=new[k]
  focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=e.msgstr))
 e.flags=[f for f in e.flags if f!='fuzzy']
assert all(e.translated() for e in source)
source.save(str(p/'django.source-aligned.sv.po'))
focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
pat=re.compile(r'%\([^)]+\)[a-z]|%[sd]|<[^>]+>|https?://[^\s"<>]+')
bad=[]
for e in focus:
 a,b=collections.Counter(pat.findall(e.msgid)),collections.Counter(pat.findall(e.msgstr))
 if a!=b:bad.append([e.msgid,dict(a-b),dict(b-a)])
(p/'structure.json').write_text(json.dumps({'entries':len(source),'new':len(focus),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
print('entries',len(source),'new',len(focus),'mismatches',len(bad))
assert not bad
js=polib.pofile(str(p/'source-djangojs.po'))
prior=polib.pofile(str(p/'prior-djangojs.sv.po'))
idx={key(e):e for e in prior}
for e in js:
 assert key(e) in idx, key(e)
 o=idx[key(e)];e.msgstr=o.msgstr;e.msgstr_plural=dict(o.msgstr_plural)
 e.flags=[f for f in e.flags if f!='fuzzy']
js.metadata=prior.metadata.copy()
assert all(e.translated() for e in js)
js.save(str(p/'djangojs.source-aligned.sv.po'))
print('JavaScript extracted',len(js),'prior',len(prior))
