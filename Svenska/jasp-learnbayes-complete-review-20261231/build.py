from pathlib import Path
import collections,json,re,polib
from html.parser import HTMLParser
r=Path(__file__).resolve().parent
src=polib.pofile(str(r/'source.pot'))
texts={}
for line in (r/'reviewed.tsv').read_text().splitlines():
 i,t=line.split('\t',1);texts[int(i)]=t
texts[0]=(r/'long-0.txt').read_text().rstrip()
texts.update({int(k):v for k,v in json.loads((r/'reviewed-prose.json').read_text()).items()})
segments=json.loads((r/'segments.json').read_text())
translations={}
for line in (r/'segments-sv.tsv').read_text().splitlines():
 i,t=line.split('\t',1);translations[int(i)]=t.replace(r'\n','\n')
translations.update({int(k):v for k,v in json.loads((r/'table-segments.json').read_text()).items()})
assert set(translations)==set(range(len(segments)))
by_source={v['source']:translations[v['id']] for v in segments}
split=r"((?<=[.!?])\s+(?=[A-Z“'(<]))"
for i in [*range(236,240),*range(248,336)]:
 chunks=re.split(split,src[i].msgid)
 texts[i]=''.join(c if j%2 else by_source[c] for j,c in enumerate(chunks))
fmt=re.compile(r'%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[sdifgexXoc%]')
class Tags(HTMLParser):
 def __init__(self):super().__init__();self.tags=[]
 def handle_starttag(self,t,a):self.tags.append(('start',t,a))
 def handle_endtag(self,t):self.tags.append(('end',t))
def tags(s):
 p=Tags();p.feed(s);return p.tags
errors=[]
for i,t in texts.items():
 s=src[i].msgid
 if collections.Counter(fmt.findall(s))!=collections.Counter(fmt.findall(t)):errors.append([i,'format',fmt.findall(s),fmt.findall(t)])
 if tags(s)!=tags(t):errors.append([i,'tags',tags(s),tags(t)])
if errors:
 print(json.dumps(errors,ensure_ascii=False,indent=2));raise SystemExit(1)
p=polib.POFile();p.metadata={'Project-Id-Version':'jaspLearnBayes PR 345','PO-Revision-Date':'2026-12-31 00:00+0000','Last-Translator':'Swedish review draft','Language-Team':'Swedish','MIME-Version':'1.0','Content-Transfer-Encoding':'8bit','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i,e in enumerate(src):
 p.append(polib.POEntry(msgid=e.msgid,msgstr=texts.get(i,'')))
p.save(str(r/'R-sv.po'))
(r/'remaining.json').write_text(json.dumps([{'index':i,'source':e.msgid} for i,e in enumerate(src) if i not in texts],ensure_ascii=False,indent=2)+'\n')
print('Granskade',len(texts),'återstår',len(src)-len(texts))
