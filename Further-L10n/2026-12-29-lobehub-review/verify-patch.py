from pathlib import Path
import collections,json,re,subprocess,tempfile,shutil
p=Path(__file__).resolve().parent
pattern=re.compile(r'\{\{[^}]+\}\}|\$\{[^}]+\}|</?[A-Za-z][A-Za-z0-9]*(?:\s[^<>]*)?\s*/?>')
def flat(d,k=()):
 if isinstance(d,dict):
  for n,v in d.items():yield from flat(v,k+(n,))
 elif isinstance(d,str):yield k,d
issues=[];count=0
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);dest=t/'locales/sv-SE';dest.mkdir(parents=True)
 for f in (p/'sv-SE').glob('*.json'):shutil.copy(f,dest/f.name)
 subprocess.run(['git','apply','--check',str(p/'proposed.patch')],cwd=t,check=True)
 subprocess.run(['git','apply',str(p/'proposed.patch')],cwd=t,check=True)
 for f in sorted(dest.glob('*.json')):
  proposed=p/'proposed/locales/sv-SE'/f.name
  if proposed.exists() and json.loads(f.read_text())!=json.loads(proposed.read_text()):
   issues.append([f.name,'patch mismatch'])
  en=dict(flat(json.loads((p/'en-US'/f.name).read_text())))
  sv=dict(flat(json.loads(f.read_text())))
  for k,v in en.items():
   count+=1
   if collections.Counter(pattern.findall(v))!=collections.Counter(pattern.findall(sv.get(k,''))):
    issues.append([f.name,list(k),'markup or interpolation'])
report={'entries':count,'issues':issues,'patch_applied':True}
(p/'qa/patch-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(count,'entries',len(issues),'issues')
if issues:raise SystemExit(1)
