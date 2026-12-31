import collections,re,polib
from html.parser import HTMLParser
src=polib.pofile('source.pot');dst=polib.pofile('catalog.po')
assert len(src)==len(dst)==428
fmt=re.compile(r'%(?:\d+\$)?[-+ #0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[sdifgexXoc%]')
class Tags(HTMLParser):
 def __init__(self):super().__init__();self.tags=[]
 def handle_starttag(self,tag,attrs):self.tags.append(('start',tag,attrs))
 def handle_endtag(self,tag):self.tags.append(('end',tag))
for a,b in zip(src,dst):
 assert (a.msgid,a.msgid_plural)==(b.msgid,b.msgid_plural)
 pairs=[(a.msgid,b.msgstr)] if not a.msgid_plural else [(a.msgid,b.msgstr_plural[0]),(a.msgid_plural,b.msgstr_plural[1])]
 for s,t in pairs:
  assert t.strip(),a.msgid
  assert collections.Counter(fmt.findall(s))==collections.Counter(fmt.findall(t)),(a.msgid,fmt.findall(s),fmt.findall(t))
  x,y=Tags(),Tags();x.feed(s);y.feed(t)
  assert x.tags==y.tags,(a.msgid,x.tags,y.tags)
print('428 entries, 3 plural pairs, printf markers and HTML tags verified')
