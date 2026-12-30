from pathlib import Path
import os,subprocess,tempfile,yaml,re,csv,json
root=Path(__file__).resolve().parent
repo=Path('/tmp/dawarich-current.LIb6Rc')
base='6473705a4a38d82a216b20874826ab489aa78990'
changes={
'family_mailer.location_request.is_requesting_your_location_on_dawarich_you_can_review_this':
'begär din position på Dawarich. Du kan granska begäran och välja att acceptera eller avböja den. Om du accepterar kan du välja hur länge positionen ska delas (1 timme, 6 timmar, 12 timmar, 24 timmar eller permanent). Visa begäran:',
'javascript.range_statistics.scope':
'Dina punkter under den valda perioden. Punkter i integritetszoner och familjens historik ingår inte.',
'achievements.collections.public_privacy_note':
'Observationer i integritetszoner räknas inte med i offentliga framsteg, som därför kan vara mindre än dina privata framsteg. Offentliga sidor och bilder pausas medan ändringar av gränser, tidszoner eller integritetszoner tillämpas.',
'route_videos.studio.videos_from_save_to_gallery_they_stay_here':
'Videor du sparat från studion. De finns kvar här tills du raderar dem eller lagringsregeln tar bort filen.',
}
def get(d,key):
 for p in key.split('.'):d=d[p]
 return d
with tempfile.TemporaryDirectory() as temp:
 env=os.environ|{'GIT_INDEX_FILE':temp+'/index'}
 def git(*args,data=None):
  return subprocess.run(['git','-C',str(repo),*args],input=data,stdout=subprocess.PIPE,check=True,env=env).stdout
 git('read-tree',base)
 git('apply','--cached',str(root.parent/'dawarich-map-language-followup/swedish-localization.patch'))
 paths={
  'family_mailer.':'config/locales/sv.yml',
  'javascript.':'config/locales/map_statistics.sv.yml',
  'achievements.':'config/locales/achievement_collections.sv.yml',
  'route_videos.':'config/locales/sv.yml',
 }
 with (root/'changes.tsv').open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['key','source','before','after'])
  for path in sorted(set(paths.values())):
   raw=git('show',':'+path).decode()
   sv=yaml.safe_load(raw)['sv']
   en_path=path.replace('.sv.yml','.en.yml') if path.endswith('.sv.yml') else 'config/locales/en.yml'
   en=yaml.safe_load(git('show',base+':'+en_path))['en']
   for key,new in changes.items():
    if next(p for prefix,p in paths.items() if key.startswith(prefix))!=path:continue
    old=get(sv,key)
    node=yaml.compose(raw)
    for part in ['sv']+key.split('.'):
     node=next(v for k,v in node.value if k.value==part)
    assert node.value==old
    w.writerow([key,get(en,key),old,new])
    raw=raw[:node.start_mark.index]+json.dumps(new,ensure_ascii=False)+raw[node.end_mark.index:]
   yaml.safe_load(raw)
   blob=git('hash-object','-w','--stdin',data=raw.encode()).decode().strip()
   git('update-index','--cacheinfo','100644,'+blob+','+path)
 (root/'swedish-localization.patch').write_bytes(git('diff','--cached','--binary',base))
 target=Path(temp)/'verify/config/locales';target.mkdir(parents=True)
 for f in git('ls-tree','-r','--name-only',base,'--','config/locales').decode().splitlines():
  if f.endswith('.en.yml') or f=='config/locales/en.yml':
   (target/Path(f).name).write_bytes(git('show',':'+f))
 for f in git('diff','--cached','--name-only',base).decode().splitlines():
  if f.startswith('config/locales/') and (f.endswith('.sv.yml') or f=='config/locales/sv.yml'):
   (target/Path(f).name).write_bytes(git('show',':'+f))
 subprocess.run(['python3',str(root/'check-integration.py'),str(target.parent.parent)],check=True)
