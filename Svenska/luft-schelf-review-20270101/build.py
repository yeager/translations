import json,re,polib
from pathlib import Path
p=Path(__file__).parent
rows=json.loads((p/'review-inventory.json').read_text())
vals={int(a):b.replace('\\n','\n') for a,b in (s.split('|',1) for s in (p/'translations.txt').read_text().splitlines())}
assert set(vals)==set(range(len(rows)))
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft Schelf review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
changes=[]
for i,r in enumerate(rows):
 source=r['body']; target='= '+vals[i]
 pattern=r'\{\s*([$-][\w-]+)'
 assert sorted(set(re.findall(pattern,source)))==sorted(set(re.findall(pattern,target))), (i,source,target)
 assert re.findall(r'(?m)^\s*\.(\w+)\s*=',source)==re.findall(r'(?m)^\s*\.(\w+)\s*=',target),i
 changes.append({'key':r['key'],'file':r['file'],'source':source,'before':(r['translation'] or {}).get('body'),'after':target})
 po.append(polib.POEntry(msgctxt=r['key'],msgid=source[2:],msgstr=target[2:]))
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(vals.values())+'\n')
print('Built',len(changes))
