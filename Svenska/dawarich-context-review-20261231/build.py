from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'
changes={
'config/locales/sv.yml':{
'javascript.poster.gallery_without_flights':'Affischer i galleriet använder GPS-rutter utan överlagrade flygrutter. Vid hämtning behålls den aktuella vyn.',
'places.drawer.merge_confirmation':'Slå ihop den valda platsen med ”%{survivor}”? Besök, taggar och anteckningar flyttas till den platsen.',
'places.management.merge_confirmation':'Slå ihop dessa platser med den valda platsen? Deras besök, taggar och anteckningar flyttas till den valda platsen. Detta går inte att ångra.',
'trips.index.create_your_first_trip_to_see_your_journeys_visualized_with':'Skapa din första resa för att se dina resor på kartor och med foton och statistik.',
'settings.background_jobs.index.gps_noise_detection_changed_in_this_release_so_your_existing':'Identifieringen av GPS-brus ändrades i den här versionen. Befintliga punkter har därför lagts i kö för en engångskontroll. Spår, statistik och sammanfattningar byggs om utifrån resultatet. Om historiken är stor kan det ta tid och vissa punkter kan visas eller försvinna från kartan när kontrollen är klar. Inga punkter raderas. Kontrollen körs i kön med lägst prioritet.',
},
'config/locales/achievement_collections.sv.yml':{
'achievements.collections.rules.milestone':'Registrera minst 10 observerade minuter i varje region som krävs under en lokal dag. Det får vara högst 10 minuter mellan punkterna i ett par och tiden däremellan räknas. Tid som registreras samtidigt av flera enheter räknas bara en gång. Flygningar och avvikelser räknas inte. En marginal på 10 km kring ekvatorn, meridianerna 0° och 180° samt polparallellen vid spelets fasta latitud 66,56° undantas. Detta registrerar närvaro på vardera sidan och bevisar ingen övergång.',
}}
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
 git('apply','--cached',str(root.parent/'dawarich-privacy-language/swedish-localization.patch'))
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
