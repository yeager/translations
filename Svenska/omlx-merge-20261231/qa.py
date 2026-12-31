from pathlib import Path
import json,re,collections,polib,plistlib
w=Path(__file__).resolve().parent.parent/'omlx-merge-work-20261231'
load=lambda p:json.loads(p.read_text())
en=load(w/'5/resolved.json');sv=load(w/'6/resolved.json')
assert en.keys()==sv.keys()
assert 'sv' in plistlib.loads((w/'0/merged').read_bytes())['CFBundleLocalizations']
pattern=re.compile(r'\{[\w.]+\}|%(?:\d+\$)?(?:ll[diu]|[@sdiuf%])')
def formats(s):return collections.Counter(pattern.findall(s))
p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for k,s in sv.items():
 assert formats(en[k])==formats(s),(k,en[k],s)
 p.append(polib.POEntry(msgctxt='web:'+k,msgid=en[k],msgstr=s))
cs=load(w/'1/resolved.json')['strings']
for k,v in cs.items():
 l=v.get('localizations',{});s=l.get('sv',{}).get('stringUnit',{}).get('value')
 if not k:continue
 assert s is not None,k
 e=l.get('en',{}).get('stringUnit',{}).get('value')
 if e is None:continue
 assert formats(e)==formats(s),(k,e,s)
 p.append(polib.POEntry(msgctxt='mac:'+k,msgid=e,msgstr=s))
p.save('catalog.po')
Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
print('Webbnycklar',len(sv),'macOS-nycklar',len(cs),'kontrollerade poster',len(p))
