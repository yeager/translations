from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'





ledger=[dict(json.loads(line),key=json.loads(line)['id']) for line in (root.parent/'dawarich-catalog-review-4-20261231/ledger.jsonl').read_text().splitlines()]
edits={
900:'Inloggningen med Apple kunde inte verifieras. Försök igen.',
906:'Ogiltigt år',
908:'Årssammanfattningen för %{year} skapas. Kom tillbaka om en stund!',
913:'Din e-postadress hos %{provider} är inte verifierad. Verifiera den hos leverantören och försök sedan igen, eller logga in med ditt befintliga lösenord.',
922:'Sessionen har gått ut. Logga in igen.',
931:'Inloggning med e-post och lösenord är inaktiverad. Logga in med OIDC.',
950:'Besöksidentifieringen kördes nyligen. Försök igen om en timme.',
951:'Ny besöksidentifiering har lagts i kö. Vi aviserar dig när den är klar.',
1031:'tecken eller fler)',
1033:'Ansluten via',
1075:'Registreringen är inte klar än. Slutför konfigureringen av prenumerationen för att starta provperioden.',
1082:'Jag driver en egen instans och utforskar demoversionen',
1092:'Lägg till din export från tidslinjen i Google Maps och äldre GPX- eller GeoJSON-filer.',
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
 git('apply','--cached',str(root.parent/'dawarich-catalog-review-4-20261231/swedish-localization.patch'))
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

 def update(path,transform):
  old=git('show',':'+path).decode()
  new=transform(old)
  assert new!=old
  blob=git('hash-object','-w','--stdin',data=new.encode()).decode().strip()
  git('update-index','--cacheinfo','100644,'+blob+','+path)
 def add_status_keys(raw,enabled,disabled):
  anchor='        user_registration_has_been_status:'
  assert raw.count(anchor)==1
  return raw.replace(anchor,'        registration_status_enabled: '+enabled+'\n        registration_status_disabled: '+disabled+'\n'+anchor)
 update('config/locales/en.yml',lambda s:add_status_keys(s,'enabled','disabled'))
 update('config/locales/sv.yml',lambda s:add_status_keys(s,'aktiverats','inaktiverats'))
 def localize_status(raw):
  old="status = enabled ? 'enabled' : 'disabled'"
  new="status = I18n.t(enabled ? 'controllers.settings.users.registration_status_enabled' : 'controllers.settings.users.registration_status_disabled')"
  assert raw.count(old)==1
  return raw.replace(old,new)
 update('app/controllers/settings/users_controller.rb',localize_status)
 (root/'swedish-localization.patch').write_bytes(git('diff','--cached','--binary',base))
 target=Path(t)/'verify/config/locales';target.mkdir(parents=True)
 for f in git('ls-tree','-r','--name-only',base,'--','config/locales').decode().splitlines():
  if f.endswith('.en.yml') or f=='config/locales/en.yml':
   (target/Path(f).name).write_bytes(git('show',':'+f))
 for f in git('diff','--cached','--name-only',base).decode().splitlines():
  if f.startswith('config/locales/') and (f.endswith('.sv.yml') or f=='config/locales/sv.yml'):
   (target/Path(f).name).write_bytes(git('show',':'+f))
 subprocess.run(['python3',str(root/'check-integration.py'),str(target.parent.parent)],check=True)
