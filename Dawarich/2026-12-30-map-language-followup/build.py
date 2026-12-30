import os,subprocess,tempfile,pathlib,json,csv,shutil,yaml,re
root=pathlib.Path(__file__).resolve().parent
workspace=root.parent
repo=pathlib.Path('/tmp/dawarich-current.LIb6Rc')
base='6473705a4a38d82a216b20874826ab489aa78990'
changes={
 'admin.settings.show.fields.map_matching_provider_hint':
  'Alternativet Automatiskt återanvänder Atlas eller ChibiGeo från Photon. Välj en leverantör för att åsidosätta det. Matchningsuppgifterna kan också användas för geokodning om du inte stänger av det under Photon.',
 'admin.settings.show.geocoding.legacy_user_settings':
  'Vissa användare hade konfigurerat egen geokodning innan den flyttades hit. Inställningarna följde inte med eftersom de saknades för vissa användare eller skilde sig åt. Konfigurera en leverantör nedan för att återaktivera geokodning för alla.',
 'stats.reverse_geocoding_stats.points_that_were_reverse_geocoded_but_had_no_data':
  'Punkter som geokodats omvänt utan att några data hittades',
}
def get(d,key):
 for p in key.split('.'):d=d[p]
 return d
with tempfile.TemporaryDirectory() as temp:
 env=os.environ|{'GIT_INDEX_FILE':temp+'/index'}
 def git(*args,data=None):
  return subprocess.run(['git','-C',str(repo),*args],input=data,stdout=subprocess.PIPE,check=True,env=env).stdout
 git('read-tree',base)
 git('apply','--cached',str(workspace/'dawarich-delivery-review/swedish-localization.patch'))
 path='config/locales/sv.yml'
 raw=git('show',':'+path).decode()
 sv=yaml.safe_load(raw)['sv']
 en=yaml.safe_load(git('show',base+':config/locales/en.yml'))['en']
 with (root/'changes.tsv').open('w',newline='') as f:
  writer=csv.writer(f,delimiter='\t');writer.writerow(['key','source','before','after'])
  for key,new in changes.items():
   old=get(sv,key)
   pattern=r'\s+'.join(re.escape(word) for word in old.split())
   assert len(re.findall(pattern,raw))==1,(key,old)
   writer.writerow([key,get(en,key),old,new])
   raw=re.sub(pattern,lambda _:new,raw,count=1)
 yaml.safe_load(raw)
 blob=git('hash-object','-w','--stdin',data=raw.encode()).decode().strip()
 git('update-index','--cacheinfo','100644,'+blob+','+path)
 (root/'swedish-localization.patch').write_bytes(git('diff','--cached','--binary',base))
 target=pathlib.Path(temp)/'verify'
 loc=target/'config/locales';loc.mkdir(parents=True)
 for f in git('ls-tree','-r','--name-only',base,'--','config/locales').decode().splitlines():
  if f.endswith('.en.yml') or f=='config/locales/en.yml':
   (loc/pathlib.Path(f).name).write_bytes(git('show',base+':'+f))
 for f in git('diff','--cached','--name-only',base).decode().splitlines():
  if f.startswith('config/locales/') and (f.endswith('.sv.yml') or f==path):
   (loc/pathlib.Path(f).name).write_bytes(git('show',':'+f))
 subprocess.run(['python3',str(root/'check-integration.py'),str(target)],check=True)
print('Prepared',len(changes),'contextual corrections')
