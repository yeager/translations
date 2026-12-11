import gzip,json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
rows=json.load(gzip.open(ROOT/'planetary-features-unreviewed-live-current.json.gz','rt',encoding='utf-8'))
ordered=['A warrior maiden; ally of Turnus.','Amata','Mother of Lavinia (wife of Aeneas).','Anchises','Aeneas\' father.','Adrastus','King of Argos, one of the seven against Thebes, and the only one to return alive.','Aeneas','Hero of the Aeneid. The son of Anchises and Venus and a member of the royal family of Troy.','Antenor','Nephew of Priam. He escaped the fall of Troy and reached Italy before Aeneas, where he founded Padua.','Oebalus','An ally of Turnus, son of Telon and Sebethis.','Coras','Brother of Tiburtus and twin brother of Catillus. He was founder of Tibur and an ally of Turnus against Aeneas.','Alcander','A Trojan defending Aeneas’ camp against the Rutulians, killed by Turnus.','Assaracus','Early king of Troy, son of Tros, brother of Ilus and Ganymede.','Lamyrus','A Rutulian with the troops besieging the camp of Aeneas.','Butes','A famous boxer who had been defeated by Dares.','Galaesus','An old Italian killed in the first fighting between Latins and Trojans while trying to make peace.','Haemon','There are two persons in the Aeneid with this name: (a) a Rutulian from a group attacking the Trojan’s camp in the absence of Aeneas, and (b) an Italian whose son, priest of Apollo and Diana, was a soldier of Turnus.','Creusa','Daughter of Priam; first wife of Aeneas.','Iasus','Phorbas','A Trojan, companion of Aeneas.','Salius','There are two persons in the Aeneid with this name: (a) a companion of Aeneas and a contestant in the foot race, and (b) a Rutulian.','Caieta','A nurse of Aeneas.','Cassandra','Daughter of Priam; she could foretell the future.','Sulmo','There are two persons in the Aeneid with this name: (a) a Rutulian in the troop of Volcens, and (b) an Italian whose sons fought for Turnus.','Catillus','Brother of Tiburtus and twin brother of Coras.','Telon','Ruler of the Teleboans on Capri; father of Oebalus.','Volcens','A Latin, leader of cavalry sent as reinforcements to Turnus.','Lausus','Son of Mezentius, killed by Aeneas.','Dido','Tyrian princess who founded Carthage.','Ilia','Also known as Rhea Silvia; Mother by Mars of Romulus and Remus, the founders of Rome.','Halys','A Trojan defending Aeneas\' camp against the Rutulian attack. He was killed by Turnus.','Italus','Ancient hero, eponymous ancestor of the Italians.','Latagus','Soldier of Aeneas.','A soldier of Turnus, killed by Aeneas.','Massicus']
overrides={
'A warrior maiden; ally of Turnus.':'Krigarkvinna och allierad till Turnus.',
'Early king of Troy, son of Tros, brother of Ilus and Ganymede.':'Forntida kung i Troja, son till Tros och bror till Ilus och Ganymedes.',
'There are two persons in the Aeneid with this name: (a) a Rutulian from a group attacking the Trojan’s camp in the absence of Aeneas, and (b) an Italian whose son, priest of Apollo and Diana, was a soldier of Turnus.':'I Aeneiden finns två personer med detta namn: (a) en rutuler i gruppen som angrep trojanernas läger när Aeneas var borta och (b) en italienare vars son, präst åt Apollo och Diana, stred i Turnus här.',
'There are two persons in the Aeneid with this name: (a) a companion of Aeneas and a contestant in the foot race, and (b) a Rutulian.':'I Aeneiden finns två personer med detta namn: (a) en följeslagare till Aeneas och deltagare i löptävlingen och (b) en rutuler.',
'Daughter of Priam; first wife of Aeneas.':'Dotter till Priam och Aeneas första hustru.',
'There are two persons in the Aeneid with this name: (a) a Rutulian in the troop of Volcens, and (b) an Italian whose sons fought for Turnus.':'I Aeneiden finns två personer med detta namn: (a) en rutuler i Volcens trupp och (b) en italienare vars söner stred för Turnus.',
'Ruler of the Teleboans on Capri; father of Oebalus.':'Härskare över teleboerna på Capri och far till Oebalus.',
'A Latin, leader of cavalry sent as reinforcements to Turnus.':'Latinare och ledare för det kavalleri som skickades som förstärkning till Turnus.',
'Tyrian princess who founded Carthage.':'Tyrisk prinsessa som grundade Kartago.',
'Also known as Rhea Silvia; Mother by Mars of Romulus and Remus, the founders of Rome.':'Även känd som Rhea Silvia. Med Mars som far födde hon Romulus och Remus, Roms grundare.',
'A Trojan defending Aeneas\' camp against the Rutulian attack. He was killed by Turnus.':'Trojan som försvarade Aeneas läger mot rutuliernas angrepp. Turnus dödade honom.',
'Ancient hero, eponymous ancestor of the Italians.':'Forntida hjälte som gett sitt namn åt italienarna.',
'Soldier of Aeneas.':'Soldat i Aeneas här.'}
by={r['source']:r for r in rows};assert len(ordered)==60 and all(src in by for src in ordered)
items=[]
for src in ordered:
 r=by[src];items.append({'translation_id':r['id'],'resource':'stellarium-planetary-features (master)','source':src,'context':r.get('context',''),'original_target':r['target'],'target':overrides.get(src,r['target']),'reviewed':True,'browser_verified':False})
(ROOT/'planetary-features-api-review-batch-028.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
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
(ROOT/'planetary-features-api-review-batch-028-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('API readback verified:',len(readback),'reviewed rows')
