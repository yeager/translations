from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'






ledger=[dict(json.loads(line),key=json.loads(line)['id']) for line in (root.parent/'dawarich-catalog-review-5-20261231/ledger.jsonl').read_text().splitlines()]
edits={
1100:'Importera från tidslinjen i Google Maps, OwnTracks, GPX, GeoJSON med mera.',
1112:'Logga in för att se din platshistorik',
1127:'Fick du inga instruktioner för att låsa upp kontot?',
1133:'Skicka instruktioner för att låsa upp kontot igen',
1186:'Det uppstod problem med uppgifterna du skickade in:',
1197:'Familjens namn',
1205:'Alla du lägger till har full åtkomst så länge din plan är aktiv. När den upphör förlorar de också åtkomsten.',
1224:'Den här inställningen är skild från delning av livepositionen. När den är aktiverad kan familjen se ditt senaste spår, inte bara din nuvarande position, på den nya kartan (v2). Endast punkter som registreras efter att du aktiverat inställningen delas.',
1244:'Det uppstod problem med uppgifterna du skickade in:',
1298:'Gäller till:',
}
changes={}
for i,new in edits.items():
 r=ledger[i]
 changes.setdefault(r['file'],{})[r['key']]=new

def node_at(raw,key):
 n=yaml.compose(raw)
 for part in ['sv']+key.split('.'):
  n=next(v for k,v in n.value if k.value==part)
 return n
with tempfile.TemporaryDirectory() as t:
 env=os.environ|{'GIT_INDEX_FILE':t+'/index'}
 def git(*args,data=None):
  return subprocess.run(['git','-C',repo,*args],input=data,stdout=subprocess.PIPE,check=True,env=env).stdout
 git('read-tree',base)
 git('apply','--cached',str(root.parent/'dawarich-catalog-review-5-20261231/swedish-localization.patch'))
 with (root/'changes.tsv').open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['file','key','before','after'])
  for path,items in changes.items():
   raw=git('show',':'+path).decode()
   for key,new in items.items():
    n=node_at(raw,key);w.writerow([path,key,n.value,new])
    raw=raw[:n.start_mark.index]+json.dumps(new,ensure_ascii=False)+raw[n.end_mark.index:]
   yaml.safe_load(raw)
   blob=git('hash-object','-w','--stdin',data=raw.encode()).decode().strip()
   git('update-index','--cacheinfo','100644,'+blob+','+path)

 (root/'swedish-localization.patch').write_bytes(git('diff','--cached','--binary',base))
 target=Path(t)/'verify/config/locales';target.mkdir(parents=True)
 for f in git('ls-tree','-r','--name-only',base,'--','config/locales').decode().splitlines():
  if f.endswith('.en.yml') or f=='config/locales/en.yml':
   (target/Path(f).name).write_bytes(git('show',':'+f))
 for f in git('diff','--cached','--name-only',base).decode().splitlines():
  if f.startswith('config/locales/') and (f.endswith('.sv.yml') or f=='config/locales/sv.yml'):
   (target/Path(f).name).write_bytes(git('show',':'+f))
 subprocess.run(['python3',str(root/'check-integration.py'),str(target.parent.parent)],check=True)
