from pathlib import Path
import polib,re,json
p=Path(__file__).parent
raw=(p/'base.po').read_text()
original=polib.pofile(raw)
ids=['sapfco','samfco','esabpfco','esabmfco','esabpfc','esabmfc','safcoi','safco','esabfcoi','esabfco','esabfci','esabfc','swafco','eswabfco','eswabfc','ro']
mapping=dict(e='k',s='s',w='e',a='m',b='b',p='p',m='i',f='t',c='t',o='o',i='i')
changes=[]
for key in ids:
 matches=[e for e in original if e.msgid==key]
 assert len(matches)==1,key
 old=matches[0].msgstr
 new='ve' if key=='ro' else ''.join(mapping[c] for c in key)
 if old==new:continue
 before=f'msgid "{key}"\nmsgstr "{old}"'
 assert raw.count(before)==1,(key,old)
 raw=raw.replace(before,f'msgid "{key}"\nmsgstr "{new}"')
 changes.append(dict(id=key,before=old,after=new))
for old,new in [('signera s(o)m, (b)åda, eller ','signera so(m), (b)åda, eller '),('a(v)visa, (a)cceptera en gång','a(v)visa, acceptera (e)n gång')]:
 assert raw.count(old)==1,(old,raw.count(old))
 raw=raw.replace(old,new)
(p/'sv.po').write_text(raw)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Ändrade valsträngar',len(changes))
