from pathlib import Path
import json,csv,difflib
root=Path(__file__).resolve().parents[1]
projects=root/'further-l10n/work-20261227'
p=projects/'lobehub-review'
fix={
'verify.report.scope.commit':'Incheckning',
'verify.report.scope.entry':'Post',
'setting.settingAgent.tag.title':'Tagg',
'spend.table.columns.trigger.enums.agent_meta':'Agentprofil',
'spend.table.columns.trigger.enums.agent_share':'Agentandel',
'eval.run.status.completed.tooltip':'Körningen och den externa poängsättningen är slutförda.',
}

def walk(d,p=()):
 if isinstance(d,dict):
  for k,v in d.items():yield from walk(v,p+(k,))
 elif isinstance(d,str):yield p,d
rows=[];found=set()
for f in sorted((p/'sv-SE').glob('*.json')):
 dest=p/'proposed/locales/sv-SE'/f.name
 d=json.loads((dest if dest.exists() else f).read_text())
 en=dict(walk(json.loads((p/'en-US'/f.name).read_text())))
 changed=False
 for path,old in list(walk(d)):
  ident=f.stem+'.'+'.'.join(path)
  if ident not in fix:continue
  obj=d
  for k in path[:-1]:obj=obj[k]
  rows.append([ident,en[path],old,fix[ident]])
  obj[path[-1]]=fix[ident];found.add(ident);changed=True
 if changed:
  dest.parent.mkdir(parents=True,exist_ok=True)
  dest.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
assert found==set(fix),set(fix)-found
patch=[]
for f in sorted((p/'proposed/locales/sv-SE').glob('*.json')):
 rel='locales/sv-SE/'+f.name
 patch.append(''.join(difflib.unified_diff((p/'sv-SE'/f.name).read_text().splitlines(True),f.read_text().splitlines(True),fromfile='a/'+rel,tofile='b/'+rel)))
(p/'proposed.patch').write_text(''.join(patch))
with (Path(__file__).resolve().parent/'changes-followup.tsv').open('w',newline='') as h:
 out=csv.writer(h,delimiter='\t');out.writerow(['key','English','previous','revised']);out.writerows(rows)
print('Reviewed',len(rows))
