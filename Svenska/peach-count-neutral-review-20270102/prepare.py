from pathlib import Path
import json,polib
p=Path(__file__).parent
root=p.parent/'peach-warning-fidelity-20270102'
fixes={
 'cleanup':{
 'duplicates.keepThisFileBody':'Behåll ”{{name}}” och flytta de andra filerna i gruppen till papperskorgen. Antal filer: {{count, number}}. Total storlek: {{size}}.',
 'links.progressChecked':'Kontrollerade länkar: {{checked}} av {{count, number}}.',
 'links.progressRechecked':'Kontrollerade länkar på nytt: {{checked}} av {{count, number}}.',
 'resourceSync.scanProgress':'Genomsökta lagringsplatser: {{completed}} av {{count, number}}.',
 'resourceSync.applyDone':'Raderade permanent poster med saknade filer ({{count, number}}) och tomma kataloger ({{dirs}}). Rensade cachefiler ({{cache}}) och frigjorde {{size}}.',
 },
 'catalog':{
 'rosterActions.followDonePartly':'Prenumererar nu på nya utgåvor. Antal personer: {{count, number}}. Antal personer utan webbplats-ID för prenumeration: {{skipped, number}}.',
 'rosterActions.trashConfirm':'Flyttar videorna till papperskorgen. Antal videor: {{assets, number}}. Antal listposter: {{count, number}}. Listposterna och profilerna finns kvar.',
 'rosterActions.deleteShared':'Filer som också hör till andra profiler: {{count, number}}. Om filerna raderas permanent försvinner de även från dessa profiler.',
 },
 'follow':{
 'addCreatorSource.shownSources':'Källor: {{shown}}/{{count, number}}',
 'sourceList.backfillProgress':'Hämtar historik. Källor klara: {{checked, number}} av {{count, number}}.',
 'sourceList.checkProgress':'Söker efter uppdateringar. Källor klara: {{checked, number}} av {{count, number}}.',
 },
 'manage':{'hdUpgrades.showingFirst':'Visar de första videorna: {{shown}} av {{count, number}}.'},
 'settings':{
 'repairCenter.waitingCount':'Antal reparationer som behöver din bekräftelse: {{count, number}}',
 'repairCenter.failedNote':'Bearbetningen misslyckades. Antal berörda videor: {{count, number}}. Försök igen i {{place}}.',
 }
}
def get(d,k):
 for x in k.split('.'):d=d[x]
 return d
rows=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c,fs in fixes.items():
 en=json.loads((root/(c+'.en.json')).read_text());sv=json.loads((root/(c+'.sv.json')).read_text())
 for k,v in fs.items():
  parent,leaf=k.rsplit('.',1);e=get(en,parent)
  a=e.get(leaf+'_one',e.get(leaf));b=get(sv,k)
  assert a and b!=v,(c,k)
  rows.append(dict(component=c,key=k,before=b,after=v,en=a))
  po.append(polib.POEntry(msgctxt=c+'.'+k,msgid=a,msgstr=v))
(p/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'));(p/'focused.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
(p/'upload.py').write_text((p.parent/'peach-primary-terminology-20270102/upload.py').read_text())
print('Prepared',len(rows))
