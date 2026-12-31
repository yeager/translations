from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'








ledger=[dict(json.loads(line),key=json.loads(line)['id']) for line in (root.parent/'dawarich-catalog-review-7-20261231/ledger.jsonl').read_text().splitlines()]
edits={
1516:'Dawarich importerade ursprungligen filen som obearbetade GPS-punkter. Filen innehåller också:',
1519:'Klicka på <strong>Extrahera</strong> för att lägga till dessa data på ditt Dawarich-konto. Befintliga punkter ändras inte. Besök och platser som Dawarich redan har identifierat från dina punkter behålls sida vid sida med de importerade.',
1522:'– platser där källappen registrerade en vistelse, med start- och sluttider.',
1527:'När alternativet är markerat behålls de färdsätt (bil, gång, cykel, kollektivtrafik) som källappen angav. Annars identifierar Dawarich färdsätten på nytt med dina inställningar.',
1538:'Filerna laddas upp direkt till lagringen. Vänta medan uppladdningen pågår.',
1540:'För filer större än 200 MB kan du komprimera dem till ett ZIP-arkiv före uppladdning. Det minskar uppladdningstiden avsevärt och risken för att anslutningen överskrider tidsgränsen.',
1554:'Recorder-filer (.rec)',
1559:'Kompletterande metadatafiler från Takeout (.json)',
1577:'Importera från PhotoPrism',
1586:'Är filen från tidslinjen i Google Maps för stor?',
1589:'Dela upp den med vårt kostnadsfria verktyg som skyddar dina data',
1603:'Punkter med koordinater och tidsstämplar som redan finns i din tidslinje utelämnades för att undvika dubbletter.',
1635:'Var du befann dig under %{year}',
1645:'Ligger efter med %{distance}',
1647:'Vid slutet av %{year}: %{distance}',
1648:'Inga data för %{year} att jämföra med.',
1653:'Hela perioden',
1655:'Analyser',
1660:'Värmekarta över aktivitet',
1665:'Analyser',
1685:'Förstagångsbesök',
1697:'aktiv tid jämfört med stillasittande',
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
 git('apply','--cached',str(root.parent/'dawarich-catalog-review-7-20261231/swedish-localization.patch'))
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
