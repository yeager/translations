from pathlib import Path
import os,subprocess,tempfile,yaml,json,csv
root=Path(__file__).resolve().parent
repo='/tmp/dawarich-current.LIb6Rc'
base='6473705a4a38d82a216b20874826ab489aa78990'














ledger=[dict(json.loads(line),key=json.loads(line)['id']) for line in (root.parent/'dawarich-catalog-review-13-20261231/ledger.jsonl').read_text().splitlines()]
edits={
2708:'Intressepunkter',
2730:'Acceleration vid löpning jämfört med cykling',
2736:'Sök efter besök och platser …',
2742:'Visa baskartan från en egen källa. Källan kan vara vektorkartplattor enligt Protomaps-schemat, XYZ-rasterplattor (båda måste innehålla {z}, {x} och {y}) eller en fullständig URL till en MapLibre-stil. Lämna tomt för att använda de inbyggda kartplattorna.',
2743:'Service och samhällsfunktioner',
2746:'Visa avancerade tröskelvärden för identifiering',
2748:'Dina punkter sammanfogade till de rutter du färdades längs.',
2769:'Högsta hastighet vid stillastående',
2778:'Den anpassade stilen visar inga etiketter eller intressepunkter. Reglagen är därför inaktiverade när stilen används.',
2788:'Spår från olika enheter slås ihop när ett spår slutar inom det här avståndet från nästa spårs början. Avståndet mellan punkter ger inte upphov till ett nytt spår.',
2791:'Längre uppehåll startar ett nytt spår och gör att resor kan använda en annan enhets registrering. Tryck på Beräkna på nytt på berörda resesidor efter ändringen för att uppdatera sparade rutter och avstånd.',
2799:'För kartplattor som bara täcker en del av världen. Områden utanför täckningen visas med kartplattor från Dawarichs standardserver. När detta aktiveras skickas därför förfrågningar om kartplattor dit.',
2835:'Vet du inte var appen sparar den exporterade filen?',
2845:'Stegvisa guider för export',
2849:'Din karta börjar med ditt nästa steg – bokstavligen.',
2870:'Inga besök motsvarar den aktuella sökningen eller de valda filtren.',
2871:'Inga besök registrerades den här dagen.',
2883:'Inga besök registrerades den här dagen.',
2897:'Ta bort besöksgrupperingen (positionspunkterna behålls)',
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
 git('apply','--cached',str(root.parent/'dawarich-catalog-review-13-20261231/swedish-localization.patch'))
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
