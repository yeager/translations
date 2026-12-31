from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'















ledger=[dict(json.loads(line),key=json.loads(line)['id']) for line in (root.parent/'dawarich-catalog-review-14-20261231/ledger.jsonl').read_text().splitlines()]
edits={
2904:'Längs vägar och stigar',
2910:'Delvis matchad mot vägar',
2911:'För vissa delar används den ursprungligen registrerade rutten.',
2916:'Spår nr',
2921:'Radera det här besöket? Dina positionspunkter behålls.',
2926:'Välj besök att slå ihop',
2930:'Användare med provkonto kan skapa högst 5 importer. Prenumerera för att importera fler filer.',
2934:'har redan en punkt på den här platsen och vid den här tidpunkten för den här användaren',
2942:'måste kunna tolkas som datum',
2956:'Docker-containrarna. Tack!',
2958:'GitHub-ärenden',
2979:'Radera den här platsen?\nAktiva besök: %{visits}. De behåller en platsbeteckning.\nTaggar för integritetszoner: %{privacy_tags}.\nWebhooks som förlorar platsen: %{webhooks}.\nHändelser för geostängsel behålls med platsnamnet. Detta går inte att ångra.',
2984:'Slå ihop den valda platsen med platsen ”%{survivor}”? Besök, taggar och anteckningar flyttas till den senare.',
2985:'Inga platser som matchar sökningen hittades',
2995:'Välj dubbletten som ska slås ihop',
3009:'Här visas platser som skapats genom besöksförslag. Det finns inga ännu.',
3022:'Radera dessa platser? Platser: %{places}. Aktiva besök som förlorar sin plats: %{visits}. Deras platsbeteckningar behålls. Platser med geostängsel: %{geofences}. Händelser för geostängsel behålls med platsnamnet och webhook-prenumerationer tas bort. Platser med taggar för integritetszoner: %{privacy}. Närliggande data kan bli synliga, även via delade länkar. Detta går inte att ångra.',
3026:'Platser vars besöksradier överlappar grupperas nedan. Granska varje grupp och välj vilken plats som ska behållas. Ingenting slås ihop automatiskt.',
3034:'Slå ihop dessa platser med den valda platsen? Deras besök, taggar och anteckningar flyttas dit. Detta går inte att ångra.',
3037:'Inga platser motsvarar dessa filter.',
3058:'Ytterligare par som inte visas här: %{number}',
3096:'Dra för att panorera och rulla för att zooma. Det som finns i ramen exporteras.',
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
 git('apply','--cached',str(root.parent/'dawarich-catalog-review-14-20261231/swedish-localization.patch'))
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
