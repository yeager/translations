import json,shutil,subprocess
from pathlib import Path
p=Path(__file__).parent
old=p.parent/'jasp-power-weblate-20270101'
sources=json.loads((old/'new-sources.json').read_text())
texts=(old/'new-sv.txt').read_text().splitlines()
edits={
'Location of the Cauchy or Student-t analysis prior under H₁.':'Läge för analysens priorfördelning av typen Cauchy eller Students t under H₁.',
'Scale of the Cauchy or Student-t analysis prior under H₁.':'Skala för analysens priorfördelning av typen Cauchy eller Students t under H₁.',
'Degrees of freedom of the Student-t analysis prior under H₁.':'Frihetsgrader för analysens t-fördelade priorfördelning under H₁.',
'Success parameter of the beta analysis prior under H₁.':'Framgångsparameter för analysens betafördelade prior under H₁.',
'Failure parameter of the beta analysis prior under H₁.':'Misslyckandeparameter för analysens betafördelade prior under H₁.',
'Success parameter of the beta H₁ design prior.':'Framgångsparameter för designens betafördelade prior under H₁.',
'Failure parameter of the beta H₁ design prior.':'Misslyckandeparameter för designens betafördelade prior under H₁.',
}
changes=[]
for s,v in edits.items():
 if s not in sources: continue
 i=sources.index(s);changes.append({'source':s,'before':texts[i],'after':v});texts[i]=v
for f in ('new-sources.json','QML-live.po','candidate.po','build.py'):
 shutil.copy(old/f,p/f)
(p/'new-sv.txt').write_text('\n'.join(texts)+'\n')
(p/'terminology-changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
subprocess.run(['python3',str(p/'build.py')],check=True)
