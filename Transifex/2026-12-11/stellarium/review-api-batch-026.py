import gzip,json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
rows=json.load(gzip.open(ROOT/'planetary-features-unreviewed-live-current.json.gz','rt',encoding='utf-8'))
ordered=['Nasreddin','Pirx','Revati','Nemo','Dorothy','Sadko','Cora','Argo Chasma','Greek mythological ship sailed by Jason and his crew, the Argonauts, from Iolcos to Colchis to retrieve the Golden Fleece, described in the “Argonautica” epic poem by Apollonius Rhodius (3rd cen. BC).','Mandjet Chasma','Egyptian boat that carries the sun god Ra across the sky in the daytime.','Caleuche Chasma','McCaffrey Dorsum','Kubrick Mons','Butler Mons','Octavia E., American author (1947-2006). Her “Xenogenesis” trilogy describes humankind’s departure from Earth and subsequent return.','Clarke Montes','Neverland Regio','Acmon','Celmis','Voltaire','Swift','Jonathan; British writer (1667-1745).','Gong Saxum','Carillon Saxum','Belgium, Netherlands, France; a percussion instrument of at least 23 cast bronze bells in fixed suspension.','Bala','West African gourd-resonated xylophone (Guinea, Senegal, Mali).','Bongo','Afro-Cuban; a pair of open bottomed drums played with both hands.','Marimba','Msondo','Tanzania; tall cylindrically shaped drum for important rituals, which “drives” the dance.','Naqqara','Drum of the Near and Middle East (Iraq, Iran, Turkey), and India; pair of clay or metal kettle drums of various sizes played with curved beaters.','Tamboril','Uruguay; barrel-shaped drum used to play the Candombe music, a style created by African slaves.','Dhol Saxum','Indian double-headed string-tensioned conical drum.','Pūniu Saxum','Hawaiian small drum with a coconut body and a single sharkskin or fishskin head laced to the bottom.','Atabaque Saxum','Afro-Brazilian one-headed barrel-shaped drum.','Bodhran Saxum','An Irish frame drum with a single membrane.','Caccavella Saxum','Italian friction drum.','Fab Dorsum','Bella Dorsum','Sumak Fossa','Indah Fossa','Totoka Saxum','Murranus','A Rutulian.','Liger','Soldier of Turnus, brother of Lucagus.','Lucagus','Metiscus','A Rutulian, charioteer of Turnus.','Prytanis']
overrides={
'Greek mythological ship sailed by Jason and his crew, the Argonauts, from Iolcos to Colchis to retrieve the Golden Fleece, described in the “Argonautica” epic poem by Apollonius Rhodius (3rd cen. BC).':'Grekiskt mytiskt skepp som Jason och hans argonauter seglade från Iolkos till Kolchis för att hämta det gyllene skinnet. Skeppet beskrivs i Apollonios Rhodios epos Argonautika (300-talet f.Kr.).',
'Carillon Saxum':'Carillon Saxum',
'Belgium, Netherlands, France; a percussion instrument of at least 23 cast bronze bells in fixed suspension.':'Belgien, Nederländerna och Frankrike: ett instrument med minst 23 fast upphängda klockor av gjuten brons.',
'West African gourd-resonated xylophone (Guinea, Senegal, Mali).':'Västafrikansk xylofon (Guinea, Senegal och Mali) med resonanslåda av kalebass.',
'Afro-Cuban; a pair of open bottomed drums played with both hands.':'Afrokubanskt instrument med två trummor utan botten som spelas med händerna.',
'Tanzania; tall cylindrically shaped drum for important rituals, which “drives” the dance.':'Tanzania: hög cylindrisk trumma för viktiga ritualer, som får dansen att komma igång.',
'Drum of the Near and Middle East (Iraq, Iran, Turkey), and India; pair of clay or metal kettle drums of various sizes played with curved beaters.':'Par av pukor av lera eller metall i olika storlekar, som spelas med böjda trumpinnar; förekommer i Irak, Iran, Turkiet och Indien.',
'Uruguay; barrel-shaped drum used to play the Candombe music, a style created by African slaves.':'Uruguay: tunnformad trumma för candombe, en musikstil skapad av förslavade afrikaner.',
'Indian double-headed string-tensioned conical drum.':'Indisk konisk trumma med skinnmembran i båda ändarna, spända med snören.',
'Hawaiian small drum with a coconut body and a single sharkskin or fishskin head laced to the bottom.':'Liten hawaiisk trumma med kropp av kokosnöt och ett skinnmembran av haj- eller fiskskinn som snöras fast undertill.',
'Afro-Brazilian one-headed barrel-shaped drum.':'Afrobrasiliansk tunnformad trumma med ett skinnmembran.',
'A Rutulian.':'En rutuler.',
'Soldier of Turnus, brother of Lucagus.':'Soldat i Turnus här, bror till Lucagus.',
'A Rutulian, charioteer of Turnus.':'Rutulisk vagnförare åt Turnus.'}
by={r['source']:r for r in rows};assert len(ordered)==60 and all(s in by for s in ordered)
items=[]
for src in ordered:
 r=by[src];items.append({'translation_id':r['id'],'resource':'stellarium-planetary-features (master)','source':src,'context':r.get('context',''),'original_target':r['target'],'target':overrides.get(src,r['target']),'reviewed':True,'browser_verified':False})
(ROOT/'planetary-features-api-review-batch-026.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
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
(ROOT/'planetary-features-api-review-batch-026-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('API readback verified:',len(readback),'reviewed rows')
