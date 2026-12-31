from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'




ledger=[dict(json.loads(line),key=json.loads(line)['id']) for line in (root.parent/'dawarich-catalog-review-3-20261231/ledger.jsonl').read_text().splitlines()]
edits={
704:'Skrivåtkomst till API:t kräver en Pro-prenumeration. Dina data har inte ändrats.',
705:'Den här funktionen kräver en Family-prenumeration.',
708:'Den här funktionen kräver en Pro-prenumeration.',
722:'Ingen väntande kontolänk.',
723:'%{pending} har nu länkats till ditt konto.',
724:'%{provider} har nu länkats till ditt konto.',
731:'Importlänken har upphört att gälla eller har redan använts. Du kan ladda upp filen igen från instrumentpanelen.',
732:'Importerar %{filename}… Du ser snart importen på instrumentpanelen.',
739:'Webbadressen har skapats på nytt.',
791:'”%{duplicate}” har slagits ihop med ”%{survivor}”, som behålls.',
816:'Testmeddelandet har lagts i kö för %{email}. Bakgrundsjobbet kontrollerar leveransen. Kontrollera inkorgen och Sidekiq vid fel.',
837:'E-postmeddelandet för lösenordsåterställning har skickats.',
889:'Reseexporten har startat. Kontrollera exportsidan när exporten är klar.',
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
 git('apply','--cached',str(root.parent/'dawarich-catalog-review-3-20261231/swedish-localization.patch'))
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
