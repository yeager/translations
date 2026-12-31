from pathlib import Path
import polib,json,re,collections
r=Path(__file__).resolve().parent
base=r.parent/'fdroid-website-readiness-20261231'
changes=json.loads((r/'changes.json').read_text());allowed={(x['component'],x['index']):x for x in changes}
def tokens(s):
 return collections.Counter(re.findall(r'https?://[^\s)>]+|\{\{[^}]+\}\}|\{\w+\}|%(?:\d+\$)?[sdi]|\x60[^\x60]+\x60',s))
for name in ['website-docs.sv.po','website-pages.sv.po','website-posts.sv.po']:
 a=polib.pofile(str(base/name));b=polib.pofile(str(r/name))
 assert len(a)==len(b)
 for i,(old,new) in enumerate(zip(a,b)):
  assert (old.msgid,old.msgctxt,old.msgid_plural,old.flags)==(new.msgid,new.msgctxt,new.msgid_plural,new.flags)
  row=allowed.get((name,i))
  assert new.msgstr==(row['after'] if row else old.msgstr)
  if row:
   assert tokens(old.msgstr)==tokens(new.msgstr),(name,i)
 print(name,len(b),'OK')
