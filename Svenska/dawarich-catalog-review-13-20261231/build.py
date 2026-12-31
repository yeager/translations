from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'













ledger=[dict(json.loads(line),key=json.loads(line)['id']) for line in (root.parent/'dawarich-catalog-review-12-20261231/ledger.jsonl').read_text().splitlines()]
edits={
2513:'👪 Family-planen för %{family} har upphört',
2517:'Din månadsöversikt för %{month} %{year} – Dawarich',
2518:'Din årssammanfattning för %{year} – Dawarich',
2525:'Öppna familjepanelen',
2526:'Öppna lagerpanelen',
2531:'Sök efter platser',
2534:'Starta eller stoppa uppspelningen',
2565:'Tillåt att du drar i punkter för att korrigera deras position.',
2566:'Tillåt att du drar i punkter för att korrigera deras position. Inställningen sparas mellan sessioner.',
2577:'Cykelparkeringar, cykeluthyrning och cykelverkstäder',
2581:'Byggnadskonturer',
2582:'Husnummer (visas vid hög zoomnivå)',
2588:'Radie för området som rensas kring besökta punkter',
2591:'Klicka för att centrera kartan på medlemmen',
2609:'Acceleration vid cykling jämfört med bilkörning',
2652:'Dölj punkter med låg noggrannhet',
2653:'Dölj även punkter vars rapporterade noggrannhet är sämre än tröskeln nedan. Det hjälper vid telefonspårning som ger brus i sidled. Låt det vara avstängt för importer från tidslinjen i Google Maps, där de ungefärliga positionerna ändå följer vägen. För att tillämpa det på historiken trycker du först på ”Tillämpa inställningar” och sedan på ”Utvärdera tidigare data på nytt”.',
2654:'Dölj avläsningar som inte kan vara en verklig position, till exempel omöjliga hopp och felaktiga koordinater. Inaktivera för att se alla ursprungliga punkter.',
2687:'Kortaste segmenttid',
2688:'Minsta antal punkter för att ta bort dimman',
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
 git('apply','--cached',str(root.parent/'dawarich-catalog-review-12-20261231/swedish-localization.patch'))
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
