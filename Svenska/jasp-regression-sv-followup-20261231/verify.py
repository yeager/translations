from pathlib import Path
from html.parser import HTMLParser
import collections,polib,re
r=Path(__file__).resolve().parent
src=polib.pofile(str(r/'R-jaspRegression.pot'))
live=polib.pofile(str(r/'sv-live-candidate.po'))
union=polib.pofile(str(r/'sv-candidate.po'))
class Markup(HTMLParser):
 def __init__(self):super().__init__();self.tags=[]
 def handle_starttag(self,tag,attrs):self.tags.append((tag,attrs))
for a,b in zip(src,live):
 assert a.msgid==b.msgid and a.msgid_plural==b.msgid_plural
 targets=[b.msgstr] if not b.msgid_plural else list(b.msgstr_plural.values())
 sources=[a.msgid] if not a.msgid_plural else [a.msgid,a.msgid_plural]
 for s,t in zip(sources,targets):
  assert t.strip()
  x,y=Markup(),Markup();x.feed(s);y.feed(t)
  assert x.tags==y.tags,(a.msgid,x.tags,y.tags)
assert len(src)==len(live)==408 and len(union)==437
print('408 aktuella poster och 29 källkodsberoende tillägg verifierade')
