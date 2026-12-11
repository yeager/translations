import gzip,json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
rows=json.load(gzip.open(ROOT/'planetary-features-unreviewed-live-current.json.gz','rt',encoding='utf-8'))
ordered=['Trojan defending Aeneas\' camp against Rutulian attack.','Mezentius','Etruscan king, ally of Turnus, father of Lausus.','Nisus','Trojan companion of Aeneas, friend of Euryalus.','Pagasus','An Etruscan killed by Camilla.','Phaleris','Amycus','A Trojan, comrade of Aeneas.','Lagus','A soldier of Turnus.','Larides','A Rutulian, member of Turnus’ army, son of Daucus, twin brother of Thymber.','Latinus','King of Latium, husband of Amata.','Fadus','A Rutulian of those besieging the men of Aeneas in their leader’s absence.','Acestes','King of Sicily.','Allecto','One of the Furies.','Amastrus','A Trojan, victim of Camilla.','Anna','Sister and confidante of Dido.','Ascanius','Son of Aeneas by Creusa.','Aulestes','Etruscan chief, ally of Aeneas.','Cretheus','A Trojan warrior who took part in the defense of Aeneas’ camp against the Rutulians.','Daucus','A Rutulian, father of the twins Thymber and Larides.','Dercennus','Ancient king of the Laurentians.','Entellus','Sicilian boxing champion.','Euryalus','A Trojan companion of Aeneas, friend of Nisus.','Eumelus','A Trojan companion of Aeneas.','Evander','Son of Mercury by Carmentis, ally of Aeneas against the Latins, mythical king of Arcadia, founded and ruled Pallanteum, built on the future site of Rome.','Herbesus','A Rutulian who besieged Aeneas\' camp.','Erulus','Superhuman son of the goddess Feronia.','Sagaris','Servant of Aeneas.','Silvius','Tereus','A Trojan, killed by Camilla.','Thymber','A Rutulian, member of Turnus’ army, son of Daucus, twin brother of Larides.','Tiburtus','Brother of the twins Catillus and Coras, founder of Tibur to which he gave his name.','Tyrrhus','Keeper of the herds for Latinus, father of Silvia.','Camilla']
overrides={
'Trojan defending Aeneas\' camp against Rutulian attack.':'Trojan som försvarar Aeneas läger mot rutuliernas angrepp.',
'An Etruscan killed by Camilla.':'Etruskisk krigare som dödades av Camilla.',
'A soldier of Turnus.':'Soldat i Turnus här.',
'King of Latium, husband of Amata.':'Kung i Latium och Amatas make.',
'A Rutulian of those besieging the men of Aeneas in their leader’s absence.':'En av rutulierna som belägrar Aeneas män när deras ledare är frånvarande.',
'Sister and confidante of Dido.':'Didos syster och förtrogna.',
'Son of Aeneas by Creusa.':'Son till Aeneas och Creusa.',
'A Rutulian, father of the twins Thymber and Larides.':'Rutulisk man, far till tvillingarna Thymber och Larides.',
'Ancient king of the Laurentians.':'Forntida kung över laurentierna.',
'A Rutulian who besieged Aeneas\' camp.':'Rutulisk man som belägrade Aeneas läger.',
'A Rutulian, member of Turnus’ army, son of Daucus, twin brother of Larides.':'Rutuler, medlem av Turnus här, son till Daucus och tvillingbror till Larides.',
'Brother of the twins Catillus and Coras, founder of Tibur to which he gave his name.':'Bror till tvillingarna Catillus och Coras. Han grundade Tibur, som fick sitt namn efter honom.',
'Keeper of the herds for Latinus, father of Silvia.':'Latinus hjordvaktare och far till Silvia.'}
by={r['source']:r for r in rows};assert len(ordered)==60 and all(x in by for x in ordered)
items=[]
for src in ordered:
 r=by[src];items.append({'translation_id':r['id'],'resource':'stellarium-planetary-features (master)','source':src,'context':r.get('context',''),'original_target':r['target'],'target':overrides.get(src,r['target']),'reviewed':True,'browser_verified':False})
(ROOT/'planetary-features-api-review-batch-027.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
t=next(z.split('=',1)[1].strip().strip('"\'') for z in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if z.startswith('TRANSIFEX_TOKEN='));base='https://rest.api.transifex.com';headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'};s=requests.Session()
def get(tid):
 for n in range(7):
  q=s.get(base+'/resource_translations/'+tid,headers=headers,timeout=60)
  if q.status_code==429 or q.status_code>=500:time.sleep(min(2**n,30));continue
  q.raise_for_status();return q.json()['data']['attributes']
 raise RuntimeError('read retry exhausted')
for x in items:
 a=get(x['translation_id'])
 if a.get('reviewed') is not False or a.get('strings',{}).get('other')!=x['original_target']:raise RuntimeError('preflight conflict: '+x['source'])
print('API preflight:',len(items),'unchanged unreviewed lines; corrections:',sum(x['target']!=x['original_target'] for x in items))
for x in items:
 body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']},'reviewed':True}}}
 for n in range(7):
  q=s.patch(base+'/resource_translations/'+x['translation_id'],headers={**headers,'Content-Type':'application/vnd.api+json'},json=body,timeout=60)
  if q.status_code==429 or q.status_code>=500:time.sleep(min(2**n,30));continue
  q.raise_for_status();break
 else:raise RuntimeError('update retry exhausted: '+x['source'])
readback=[]
for x in items:
 a=get(x['translation_id']);v=a.get('strings',{}).get('other')
 if v!=x['target'] or a.get('reviewed') is not True:raise RuntimeError('readback mismatch: '+x['source'])
 readback.append({'translation_id':x['translation_id'],'source':x['source'],'target':v,'reviewed':True})
(ROOT/'planetary-features-api-review-batch-027-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('API readback verified:',len(readback),'reviewed rows')
