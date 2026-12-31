from pathlib import Path
from html.parser import HTMLParser
import collections,json,polib,re,yaml
r=Path(__file__).resolve().parent
def flat(d,p=()):
    if isinstance(d,dict):
        for k,v in d.items():yield from flat(v,p+(str(k),))
    elif isinstance(d,str):yield '.'.join(p),d
def load(n):return dict(flat(yaml.safe_load((r/n).read_text())))
en,sv,master=map(load,['en.yml','sv.yml','master-en.yml'])
class Markup(HTMLParser):
    def __init__(self):super().__init__();self.tags=[];self.links=[]
    def handle_starttag(self,tag,attrs):
        self.tags.append(tag);self.links.extend(v for k,v in attrs if k=='href')
    def handle_startendtag(self,tag,attrs):self.handle_starttag(tag,attrs)
issues=[]
if en.keys()!=sv.keys():issues.append('key mismatch')
if any(en.get(k)!=v for k,v in master.items()):issues.append('Existing English source drift')
p=polib.POFile()
p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv','Project-Id-Version':'Godot website',
            'PO-Revision-Date':'2026-12-30 00:00+0000','Last-Translator':'Local audit','Language-Team':'Swedish'}
for k in sorted(en.keys()&sv.keys()):
    a,b=Markup(),Markup();a.feed(en[k]);b.feed(sv[k])
    if collections.Counter(a.tags)!=collections.Counter(b.tags) or a.links!=b.links:issues.append([k,'markup'])
    p.append(polib.POEntry(msgctxt=k,msgid=en[k],msgstr=sv[k]))
p.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(sv.values()))
report={'english':len(en),'swedish':len(sv),'issues':issues}
(r/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
raise SystemExit(bool(issues))
