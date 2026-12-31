from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'


















ledger=[dict(json.loads(line),key=json.loads(line)['id']) for line in (root.parent/'dawarich-catalog-review-17-20261231/ledger.jsonl').read_text().splitlines()]
edits={
3500:'Sammanfattning av förra månaden, skickas den 2:a.',
3503:'Lägger ett testmeddelande i kön för samma bakgrundsprocess som används för systemets e-postmeddelanden',
3520:'Dawarich är ett fritt projekt med öppen källkod. Ditt stöd hjälper till att täcka värdkostnader, finansiera utvecklingen och hålla projektet vid liv. Du kan stödja oss via någon av dessa plattformar:',
3527:'Du finns inte med i listan över supportrar. Kontrollera att du använder samma e-postadress eller GitHub-användarnamn som på donationsplattformen.',
3530:'Supportarmärket visas i navigeringsfältet',
3538:'pausad medan den är arkiverad',
3539:'API-nyckel för AirTrail',
3540:'AirTrail-integration',
3541:'Flygningar med ett registrerat spår i AirTrail ritas längs spåret, övriga som bågar. Spår kräver AirTrail 3.13 eller senare och en API-nyckel med behörigheten tracks.read.',
3548:'Anslut dina verktyg för fotohantering för att se dina foton på kartan. Integrationerna med Immich och PhotoPrism ingår i Pro-planen.',
3553:'(för att komplettera foton).',
3555:'Finns i PhotoPrism under inställningar → Bibliotek',
3559:'API-nyckel för Immich',
3564:'API-nyckel för PhotoPrism',
3565:'PhotoPrism-integration',
3580:'Hoppa över verifiering av SSL-certifikat (självsignerade certifikat)',
3587:'Använd grundläggande autentisering för en skyddad omvänd proxy eller en bearer-token för en kompatibel proxy eller förgrening. TeslaMateApis ordinarie läsändpunkter använder inte dess API_TOKEN.',
3591:'Slutförda körningar synkroniseras automatiskt en gång om dagen. Pågående körningar och parkeringspositioner är inte tillgängliga via TeslaMateApi.',
3602:'Importera platshistorik från den sparade anslutningen. Befintliga punkter skapas inte på nytt.',
3612:'Importera alla tillgängliga månader från den sparade enheten. Befintliga punkter skapas inte på nytt.',
3626:'Basadress för %{service}',
3635:'Importerar valda resor …',
3660:'Inga TREK-resor valdes. Befintliga resplaner behölls och synkroniseras inte längre.',
3670:'TREK är inaktiverat. Anslut det igen med en ny API-nyckel innan du synkroniserar.',
3672:'Synkroniseringen med TREK har lagts i kö.',
3687:'Tvåfaktorsautentisering ger ett extra säkerhetslager genom att kräva en kod från din autentiseringsapp (Google Authenticator, Authy med flera) när du loggar in.',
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
 git('apply','--cached',str(root.parent/'dawarich-catalog-review-17-20261231/swedish-localization.patch'))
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
