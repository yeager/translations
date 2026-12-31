from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'



ledger=[dict(json.loads(line),key=json.loads(line)['id']) for line in (root.parent/'dawarich-catalog-review-2-20261231/ledger.jsonl').read_text().splitlines()]
edits={
511:'En registrerad rutt och samma rutt anpassad till vägnätet',
512:'Växla mellan den registrerade rutten och rutten längs vägnätet.',
513:'Vägmatchad rutt',
514:'Ursprunglig rutt',
517:'ChibiGeo: ett lyckat test kräver ett anrop.',
525:'Externt driftad tjänst. Kräver API-nyckel.',
526:'Externt driftad tjänst. Kräver API-nyckel.',
528:'Geokodare med öppen källkod. Använd en server som driftas åt dig eller kör en egen.',
543:'Kartmatchningstjänsten %{version} svarade, men funktionen för ruttberäkning är inte redo.',
548:'Ange endast ett värdnamn med eventuell port eller sökväg, utan blanksteg.',
549:'Språket måste anges med en tvåbokstavskod, till exempel en eller nl, eller som default.',
553:'Avvisat: låst av %{variables}.',
616:'Ogiltig eller utgången verifieringsbegäran: %{message}',
669:'URL:en för kartplattor måste innehålla platshållarna {z}, {x} och {y} eller vara en URL till en MapLibre-stil',
673:'Ogiltig hemlighet för webhook',
675:'För gammal händelse',
685:'Ogiltig hemlighet för webhook',
690:'Minst 2 besök måste väljas för sammanslagning',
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
 git('apply','--cached',str(root.parent/'dawarich-catalog-review-2-20261231/swedish-localization.patch'))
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
