from pathlib import Path
import json,polib,re,xml.etree.ElementTree as ET
p=Path(__file__).parent
def xml(f):
 r=ET.parse(f).getroot()
 return {str((e.tag,e.get('name'),q.get('quantity') if q is not e else '')):re.sub(r'\s+', ' ', ''.join(q.itertext())).strip() for e in r for q in (list(e) if e.tag=='plurals' else [e])}
def flatten(o,k=''):
 out={}
 if isinstance(o,dict):
  for key,v in o.items():out.update(flatten(v,k+'.'+key))
 elif isinstance(o,str):out[k]=o
 return out
po=polib.POFile();po.metadata={'Language':'sv','Plural-Forms':'nplurals=2; plural=(n != 1);','Content-Type':'text/plain; charset=UTF-8'}
texts=[]
for c,ext,fn in [('f-droid','xml',xml),('website','json',lambda f:flatten(json.loads(f.read_text()))),('website-tutorials','json',lambda f:flatten(json.loads(f.read_text())))]:
 a=fn(p/f'{c}-en.{ext}');b=fn(p/f'{c}-sv.{ext}')
 for k,v in a.items():
  if k not in b:continue
  po.append(polib.POEntry(msgctxt=c+':'+k,msgid=v,msgstr=b[k]));texts.append(b[k])
a=polib.pofile(str(p/'fdroidserver-en.po'));b=polib.pofile(str(p/'fdroidserver-sv.po'))
for e in b:
 if e.msgid and not e.obsolete:
  po.append(polib.POEntry(msgctxt='fdroidserver:'+(e.msgctxt or ''),msgid=e.msgid,msgstr=e.msgstr,msgid_plural=e.msgid_plural,msgstr_plural=e.msgstr_plural))
  texts.extend(e.msgstr_plural.values() if e.msgid_plural else [e.msgstr])
po.save(str(p/'catalog.po'))
(p/'text.txt').write_text('\n'.join(texts)+'\n')
print('Catalog entries',len(po))
