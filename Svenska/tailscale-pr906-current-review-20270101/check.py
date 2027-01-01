from pathlib import Path
import xml.etree.ElementTree as ET,re,json,polib,collections
p=Path(__file__).resolve().parent
def entries(path):
 return {n.attrib['name']:n for n in ET.parse(path).getroot() if 'name' in n.attrib}
en=entries(p/'en-strings.xml');sv=entries(p/'sv-strings.xml')
def txt(n):return ''.join(n.itertext())
fmt=re.compile(r'%(?:\d+\$)?[-#+ 0,(]*\d*(?:\.\d+)?[a-zA-Z%]')
def sig(s):return collections.Counter(x for x in fmt.findall(s) if x!='%%')
issues=[];po=polib.POFile();po.metadata={'Project-Id-Version':'Tailscale Android','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for k,n in en.items():
 if n.get('translatable')=='false':continue
 if k not in sv:issues.append([k,'missing']);continue
 a,b=txt(n),txt(sv[k])
 if sig(a)!=sig(b):issues.append([k,'format',a,b])
 po.append(polib.POEntry(msgctxt=k,msgid=a,msgstr=b))
for k in sv.keys()-en.keys():issues.append([k,'extra'])
po.save(str(p/'review.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr.replace('\n',' ') for e in po)+'\n')
(p/'issues.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
print('Source',len(en),'Swedish',len(sv),'translated',len(po),'issues',len(issues))
a=entries(p/'en-string-arrays.xml');b=entries(p/'sv-string-arrays.xml')
expected={k for k,n in a.items() if n.get('translatable')!='false'}
assert set(b)==expected,(set(b),expected)
for k in expected:
 assert len(a[k])==len(b[k]),k
 for x,y in zip(a[k],b[k]):assert sig(txt(x))==sig(txt(y)),k
print('Arrays',len(expected),'matching items',sum(len(b[k]) for k in expected))
