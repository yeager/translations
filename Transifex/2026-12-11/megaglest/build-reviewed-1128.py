import json,re
from pathlib import Path
import polib
D=Path('.')
bases=['tm-exact','main-first-160','main-next-160','main-third-160','megapack-first-160','megapack-second-160','last-64']
new=[x for b in bases for x in json.loads((D/(b+'-proposal.json')).read_text())]
review=json.loads((D/'existing-review-readback.json').read_text())
allrows=new+[{**x,'target_forms':x['readback']} for x in review]
if len(allrows)!=1128 or len({x['id'] for x in allrows})!=1128: raise SystemExit('Expected 1128 unique rows')
ph=re.compile(r'%(?:\d+\$)?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn%]|\{[A-Za-z_][\w.]*\}|\$\{[^}]+\}')
p=polib.POFile();p.metadata={'Project-Id-Version':'MegaGlest','PO-Revision-Date':'2026-12-11 00:00+0100','Last-Translator':'Swedish translation review','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in allrows:
 src=x['source'];dst=x['target_forms'].get('other') or next(iter(x['target_forms'].values()),'')
 if src.count('\n')!=dst.count('\n'): raise SystemExit('newline mismatch '+x['id'])
 if sorted(ph.findall(src))!=sorted(ph.findall(dst)): raise SystemExit('placeholder mismatch '+x['id'])
 e=polib.POEntry(msgctxt=x['resource']+'::'+x['key'],msgid=src,msgstr=dst);e.comment='Resource: '+x['resource'];p.append(e)
p.save('reviewed-1128.sv.po')
(D/'reviewed-1128-readback.json').write_text(json.dumps(allrows,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(p),'unique_ids':len({x['id'] for x in allrows}),'newline_placeholder_integrity':'matched'}))
