from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'









ledger=[dict(json.loads(line),key=json.loads(line)['id']) for line in (root.parent/'dawarich-catalog-review-8-20261231/ledger.jsonl').read_text().splitlines()]
edits={
1706:'Stillasittande och aktiv tid',
1733:'framme omkring %{hour}',
1752:'Var du tillbringade dagarna',
1754:'Var du tillbringade timmarna',
1760:'Ute och på språng',
1772:'Analys',
1788:'3 dagar ägnade åt att utforska',
1815:'”Den stora bilresan genom Europa”',
1833:'Månad med längst sträcka',
1842:'Bortfiltrerad: omöjlig hastighet mellan närliggande punkter',
1843:'Bortfiltrerad: låg noggrannhet (%{accuracy} m, tröskel %{threshold} m)',
1873:'Har upphört att gälla',
1887:'Radera alla demodata?\n\nDetta tar bort demopunkterna, besöken, platserna, taggarna, spåren och Pragresan.\n\nDina riktiga data påverkas INTE. Till dem räknas allt du själv har importerat, redigerat, bekräftat eller skapat.',
1889:'En månads spårning i Berlin och en helgresa till Prag läggs till. Vänta medan punkter, besök och platser förbereds.',
1898:'Delar sedan %{date} (historik för %{count} dag)',
1899:'Delar sedan %{date} (historik för %{count} dagar)',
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
 git('apply','--cached',str(root.parent/'dawarich-catalog-review-8-20261231/swedish-localization.patch'))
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
