from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'












ledger=[dict(json.loads(line),key=json.loads(line)['id']) for line in (root.parent/'dawarich-catalog-review-11-20261231/ledger.jsonl').read_text().splitlines()]
edits={
2307:'URL:en för kartplattor måste innehålla platshållarna {z}, {x} och {y} eller vara en URL till en MapLibre-stil',
2315:'Endast tillgängligt för kartplatte-URL:er med {z}/{x}/{y} – en URL till en MapLibre-stil ersätter hela baskartan',
2323:'Upphör att gälla om %{time}',
2329:'Färgstopp',
2333:'Redigera färggradient efter hastighet',
2360:'Ansluten till liveuppdateringar',
2361:'Liveuppdateringar pausade. Nya positioner kan fördröjas. Återansluter automatiskt.',
2447:'Kontrollen av GPS-brus är klar',
2453:'Platsdata för din äldsta månad arkiveras snart. Uppgradera till Pro för att behålla hela historiken sökbar.',
2476:'En annan besöksidentifiering pågår redan. Försök igen om några minuter.',
2479:'Inga punkter att söka efter besök bland.',
2480:'Ny besöksidentifiering',
2481:'Ny besöksidentifiering pågår redan',
2482:'Ny besöksidentifiering är klar',
2483:'Ny besöksidentifiering misslyckades',
2484:'Ny besöksidentifiering är delvis klar',
2487:'%{visits} under %{ok_months} av %{months}. Bearbetningen av 1 månad misslyckades. Kör igen efter väntetiden.',
2488:'%{visits} under %{ok_months} av %{months}. Bearbetningen av %{count} månader misslyckades. Kör igen efter väntetiden.',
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
 git('apply','--cached',str(root.parent/'dawarich-catalog-review-11-20261231/swedish-localization.patch'))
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
