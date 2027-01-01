from pathlib import Path
import json,polib
p=Path(__file__).parent
root=p.parent/'peach-warning-fidelity-20270102'
en=json.loads((root/'manage.en.json').read_text());sv=json.loads((root/'manage.sv.json').read_text())
fixes={
 'completionPrompt.done':'Klart. Hämtade omslag: {{count, number}}. Skapade förhandsvisningar: {{previews}}.',
 'scanFetch.profilesFilled':'Ifyllda skådespelarprofiler. Alias: {{count, number}}. Avatarer: {{avatars}}.',
 'reviewPage.notCompletedSuffix':', ej slutförda: {{count, number}}',
 'batchDock.selected':'Markerade: {{count, number}}',
 'reviewToolbar.selectedCount':'Markerade: {{count, number}}',
}
def get(d,k):
 for x in k.split('.'):d=d[x]
 return d
rows=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,v in fixes.items():
 parent,leaf=k.rsplit('.',1);e=get(en,parent)
 a=e.get(leaf+'_one',e.get(leaf));b=get(sv,k)
 assert a and b!=v
 rows.append(dict(component='manage',key=k,before=b,after=v,en=a))
 po.append(polib.POEntry(msgctxt=k,msgid=a,msgstr=v))
(p/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'));(p/'focused.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
(p/'upload.py').write_text((p.parent/'peach-primary-terminology-20270102/upload.py').read_text())
print('Prepared',len(rows))
