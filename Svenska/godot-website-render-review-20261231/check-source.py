from pathlib import Path
from html.parser import HTMLParser
import collections,json,re,yaml
r=Path(__file__).resolve().parent
def flat(x,p=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+(str(k),))
 elif isinstance(x,str):yield '.'.join(p),x
class Markup(HTMLParser):
 def __init__(self):super().__init__();self.tags=[];self.links=[]
 def handle_starttag(self,tag,attrs):
  self.tags.append(tag);self.links.extend(v for k,v in attrs if k=='href')
 def handle_startendtag(self,tag,attrs):self.handle_starttag(tag,attrs)
en,sv=[dict(flat(yaml.safe_load((r/(l+'.yml')).read_text()))) for l in ['en','sv']]
assert en.keys()==sv.keys()
for k in en:
 assert sv[k].strip(),k
 a,b=Markup(),Markup();a.feed(en[k]);b.feed(sv[k])
 assert collections.Counter(a.tags)==collections.Counter(b.tags) and a.links==b.links,k
used=set(re.findall(r'{%\s*t\s+([\w.]+)\s*%}',(r/'home.html').read_text()))
assert used<=en.keys(),used-en.keys()
print(json.dumps({'english':len(en),'swedish':len(sv),'home_template_keys':len(used),'markup_and_links':'passed'},indent=2))
