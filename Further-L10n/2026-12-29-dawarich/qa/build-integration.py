from pathlib import Path
import subprocess,shutil,yaml,collections,re,json
p=Path(__file__).resolve().parents[1]
src=p/'upstream'
out=p/'integration'
if out.exists(): shutil.rmtree(out)
(out/'config/locales').mkdir(parents=True)
shutil.copy(p/'main-draft/sv.yml',out/'config/locales/sv.yml')
for f in (p/'proposed/config/locales').glob('*.sv.yml'):shutil.copy(f,out/'config/locales'/f.name)
app=(src/'config/application.rb').read_text()
old='%i[en de es fr pl ca zh ru]'
assert app.count(old)==1
(out/'config/application.rb').write_text(app.replace(old,'%i[en de es fr pl ca zh ru sv]'))
patch=[]
for f in sorted(out.rglob('*')):
 if not f.is_file():continue
 rel=f.relative_to(out)
 if rel==Path('config/application.rb'):
  cp=subprocess.run(['diff','-u','--label','a/'+str(rel),'--label','b/'+str(rel),str(src/rel),str(f)],capture_output=True,text=True)
 else:
  cp=subprocess.run(['diff','-u','--label','/dev/null','--label','b/'+str(rel),'/dev/null',str(f)],capture_output=True,text=True)
 assert cp.returncode==1
 patch.append('diff --git a/'+str(rel)+' b/'+str(rel)+'\n'+('new file mode 100644\n' if rel!=Path('config/application.rb') else '')+cp.stdout)
(p/'integration.patch').write_text(''.join(patch))
print('integration files',len(list((out/'config/locales').glob('*.yml'))))
