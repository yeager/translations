import collections,re,polib
from html.parser import HTMLParser
class Tags(HTMLParser):
 def __init__(self):super().__init__();self.tags=[]
 def handle_starttag(self,t,a):self.tags.append(('start',t,a))
 def handle_endtag(self,t):self.tags.append(('end',t))
fmt=re.compile(r'%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[sdifgexXoc%]|%\d+|%n')
for name in ['R','QML']:
 src=polib.pofile(name+'-source.pot');dst=polib.pofile(name+'-sv.po')
 assert [(e.msgctxt,e.msgid,e.msgid_plural) for e in src]==[(e.msgctxt,e.msgid,e.msgid_plural) for e in dst]
 for a,b in zip(src,dst):
  assert b.msgstr.strip(),a.msgid
  assert collections.Counter(fmt.findall(a.msgid))==collections.Counter(fmt.findall(b.msgstr)),a.msgid
  x,y=Tags(),Tags();x.feed(a.msgid);y.feed(b.msgstr)
  assert x.tags==y.tags,(a.msgid,x.tags,y.tags)
 print(name,len(dst),'source keys, format markers and HTML tags verified')
