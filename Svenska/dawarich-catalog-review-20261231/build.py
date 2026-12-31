from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'

ledger=[dict(json.loads(line), key=json.loads(line)['id']) for line in (root/'ledger.jsonl').read_text().splitlines()]
edits={
9:'%{percent}% · %{area} km² utforskad yta',
10:'Stadsutforskning · nivå %{percent}%',
11:'Utforska stadens mark, en registrerad H3-cell i taget.',
16:'Återvänd till samma plats vid olika tider på året.',
25:'Söder om Antarktiscirkeln',
26:'Norr om Arktiscirkeln',
30:'Offentliga kort visar normalt en generell stadssiluett och uppnådd nivå. En delad mosaik döljer alla celler som berör en integritetszon och beräknar de offentliga framstegen på nytt. De kan vara mindre än dina privata framsteg.',
32:'Den här pilotkatalogen omfattar nationalparkerna Harz, Sachsiska Schweiz och Eifel i Tyskland samt Rila, Pirin och Centrala Balkan i Bulgarien. Det är ett utvalt regionalt urval, inte en fullständig lista. Ytterligare parker kräver en versionshanterad kataloguppdatering.',
47:'Registrerat besök',
71:'Vår',
72:'Sommar',
65:'Registrera 30 observerade minuter inom parkens gräns under en lokal dag. Det får vara högst 10 minuter mellan på varandra följande punkter och tiden däremellan räknas. Tid som registreras samtidigt av flera enheter räknas bara en gång. Förflyttning är tillåten, men flygningar och avvikelser räknas inte.',
}
edits.update({
119:'Det gick inte att kopiera automatiskt. Markera länken eller koden och kopiera den manuellt.',
138:'Du har utforskat %{region}!',
141:'Importera din platshistorik och se vilka kort som låses upp utan att registrera besök på någon plats.',
143:'Din historik kan redan ha gett dig detta.',
152:'öppen källkod, kan köras på egen server eller i molnet',
})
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
 git('apply','--cached',str(root.parent/'dawarich-privacy-review-20261231/swedish-localization.patch'))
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
