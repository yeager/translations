import gzip,json
from pathlib import Path
root=Path(__file__).parent
rows=json.load(gzip.open(root/'planetary-features-live-after-batch-013.json.gz','rt',encoding='utf-8'))
reviewed_sources=[
'Insitor','Asari','Ernutet','Consus','Italian agricultural god who watched over the harvested and stored crop.','Aristaeus','Duginavi','Kogi (N. Colombia) god, who taught people agriculture.','Hakumyi','Paraguay, Brazil, and Bolivia spirit helpful in gardening.','Laukumate','Xochipilli','Kiriamma','Megwomets','Begbalel','Centeotl','Cacaguat','Ialonus','Razeka','Hatipowa','Braciaca','Jacheongbi','Korean Earth goddess who brought 5 grains to Jeju island, and began agriculture.','Ratumaibulu','Gerber Catena','Udmurt (Volga-Ural Region, Russia) agricultural festival after the spring sowing (June).','Mordvinian (Volga River Region, Russia) agricultural festival.','Tamil (Sri Lanka and S. India) harvest festival observed in mid-January. It is a time for giving thanks to nature.','Nigerian (Zuru Emirate, Kebbi State) harvest festival.','Pasola Facula','Cerealia Facula','The major festival in Ancient Rome to celebrate for the grain goddess Ceres (8 days in mid- to late April).','Vinalia Faculae','Roman wine festivals, celebrated twice a year: on April 23 when the new wine was tasted and August 19 when the new wine was opened for all.','Nabanna Fossa']
overrides={
'Insitor':'Insitor',
'Consus':'Consus',
'Kogi (N. Colombia) god, who taught people agriculture.':'Kogi (norra Colombia): gud som lärde människorna jordbruk.',
'Paraguay, Brazil, and Bolivia spirit helpful in gardening.':'Ande i Paraguay, Brasilien och Bolivia som hjälper till med trädgårdsarbete.',
'Korean Earth goddess who brought 5 grains to Jeju island, and began agriculture.':'Koreansk jordgudinna som förde med sig 5 sädesslag till ön Jeju och införde jordbruket.',
'Udmurt (Volga-Ural Region, Russia) agricultural festival after the spring sowing (June).':'Udmurtisk jordbruksfestival efter vårsådden (juni) i Volga-Uralregionen (Ryssland).',
'Mordvinian (Volga River Region, Russia) agricultural festival.':'Mordvinsk jordbruksfestival (Volgaområdet i Ryssland).',
'Tamil (Sri Lanka and S. India) harvest festival observed in mid-January. It is a time for giving thanks to nature.':'Tamilsk skördefest (Sri Lanka och södra Indien) som firas i mitten av januari. Då tackar man naturen.',
'Nigerian (Zuru Emirate, Kebbi State) harvest festival.':'Nigeriansk skördefest (emiratet Zuru, delstaten Kebbi).',
'The major festival in Ancient Rome to celebrate for the grain goddess Ceres (8 days in mid- to late April).':'Antikens Roms viktigaste festival till ära för spannmålsgudinnan Ceres (8 dagar från mitten till slutet av april).'}
by_source={r['source']:r for r in rows}
assert len(reviewed_sources)==35, len(reviewed_sources)
items=[]
for src in reviewed_sources:
 r=by_source[src]
 items.append({'translation_id':r['id'],'source':src,'previous_target':r['target'],'target':overrides.get(src,r['target']),'reviewed':True,'browser_verified':True,'context':r.get('context','')})
(root/'browser-review-batch-022.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('wrote',len(items),'items; changed',sum(i['previous_target']!=i['target'] for i in items))
