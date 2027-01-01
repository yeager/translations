from pathlib import Path
import json,polib
p=Path(__file__).parent
root=p.parent/'peach-warning-fidelity-20270102'
en=json.loads((root/'shell.en.json').read_text())['batchJunk'];sv=json.loads((root/'shell.sv.json').read_text())['batchJunk']
fixes={
 'doneNotJunk':'Ändrade status till ”Inte skräp” för {{count, number}} objekt',
 'markNotJunk':'Markera som ”Inte skräp”',
 'confirmNotJunk':'Ändrar status för de valda filerna till ”Inte skräp” och tar bort dem från kön ({{count, number}}).',
}
rows=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,v in fixes.items():
 a=en.get(k+'_one',en.get(k));assert a and sv[k]!=v
 rows.append(dict(component='shell',key='batchJunk.'+k,before=sv[k],after=v,en=a))
 po.append(polib.POEntry(msgctxt='batchJunk.'+k,msgid=a,msgstr=v))
(p/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'));(p/'focused.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
(p/'upload.py').write_text((p.parent/'peach-primary-terminology-20270102/upload.py').read_text())
print('Prepared',len(rows))
