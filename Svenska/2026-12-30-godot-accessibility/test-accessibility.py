from pathlib import Path
from html.parser import HTMLParser
import re,yaml,json
p=Path(__file__).parent
en=yaml.safe_load((p/'en.yml').read_text())
sv=yaml.safe_load((p/'sv.yml').read_text())
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.values=[]
 def handle_starttag(self,tag,attrs):
  self.values.extend(v for k,v in attrs if k in ('title','alt') and v)
report={}
for lang,cat in [('en',en),('sv',sv)]:
 html,n=re.subn(r'{% t home\.accessibility\.(\w+) %}',lambda m:cat['home']['accessibility'].get(m[1],en['home']['accessibility'][m[1]]),(p/'home.html').read_text())
 assert n==5
 parser=Parser();parser.feed(html)
 assert all(v in parser.values for v in cat['home']['accessibility'].values())
 report[lang]={'attributes_checked':n,'passed':True}
(p/'render-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
