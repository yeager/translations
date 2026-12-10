import json
from pathlib import Path
import polib
D=Path(__file__).parent
rows=json.loads((D/'live.json').read_text())
translations={
400:'Charkiv',401:'Kyjiv',402:'Sevastopol',403:'Sankt Petersburg',404:'Arkangelsk',405:'Volgograd',406:'Astrakhan',407:'Baku',408:'Minsk',409:'München',410:'Hamburg',411:'Bukarest',412:'Milano',413:'Neapel',414:'Oslo',415:'Trondheim',416:'Stockholm',417:'Åbo',418:'Sofia',419:'Wien',420:'Belgrad',421:'Reykjavík',422:'Bryssel',423:'Manchester',424:'Saratov',425:'Brjansk',426:'Riga',427:'Smolensk',428:'Rostov',429:'Kazan',430:'Novgorod',431:'Zagreb',432:'Kraków',433:'Stuttgart',434:'Lviv',435:'Genève',436:'Tirana',437:'Bordeaux',438:'Köln',439:'Sevilla',440:'Tunis',441:'Belfast',442:'Sarajevo',443:'Izmir',444:'Aleppo',445:'Kaliningrad',446:'Cardiff',447:'Antalya',448:'Köpenhamn',449:'Amsterdam',450:'Luleå',451:'Murmansk',452:'Prag',453:'Florens',454:'Birmingham',455:'Venedig',456:'Aberdeen',457:'Kreta',458:'Färöarna',459:'Tjeljabinsk',460:'Jekaterinburg',461:'Vladivostok',462:'Omsk',463:'Krasnojarsk',464:'Petropavlovsk-Kamtjatskij',465:'Ulan Bator',466:'Irkutsk',467:'Jakutsk',468:'Alger',469:'Tripoli',470:'Benghazi',471:'Alexandria',472:'Nouakchott',473:'Port Said',474:'Aswan',475:'Kanarieöarna',476:'Luanda',477:'Khartum',478:'Addis Ababa',479:'Kampala',480:'Harare',481:'Kano',482:'Dar es Salaam',483:'Mogadishu',484:'Maputo',485:'Lusaka',486:'Abidjan',487:'Accra',488:'Bamako',489:'Antananarivo',490:'Durban',491:'Dakar',492:'Windhoek',493:'Kigali',494:'Bangui',495:'Gaborone',496:'Niamey',497:'Djibouti',498:'Libreville',499:'Lilongwe',
}
assert set(translations)==set(range(400,500))
proposal=[];batch=[]
for i in range(400,500):
 r=rows[i]; source=(r.get('source') or {}).get('other',''); assert source
 proposal.append({'i':i,'key':r['key'],'source':source,'string_id':r['string_id'],'translation_id':r['translation_id'],'previous_target':(r.get('target') or {}).get('other','')})
 batch.append({'i':i,'t':translations[i]})
(D/'review-proposal-0400-0499.json').write_text(json.dumps(proposal,ensure_ascii=False,indent=2)+'\n')
(D/'batch-0400-0499.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenXcom Mods / Final Mod Pack','Report-Msgid-Bugs-To':'https://explore.transifex.com/openxcom/openxcom/','POT-Creation-Date':'','PO-Revision-Date':'2026-12-10 00:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i in range(400,500):
 r=rows[i];source=(r.get('source') or {}).get('other','')
 po.append(polib.POEntry(msgid=source,msgstr=translations[i],msgctxt=r['key'],comment=f"Transifex row {i}"))
po.save(str(D/'final-mod-pack-reviewed-0400-0499.sv.po'))
# Export only exact TM pairs whose Swedish city form was judged suitable for this location label.
tm=polib.pofile('tools/swedish-tm/sv-transifex.po'); by_source={e.msgid:e.msgstr for e in tm if e.msgstr};matches=[]
for i in range(400,500):
 r=rows[i];src=(r.get('source') or {}).get('other','')
 if src in by_source and translations[i]==by_source[src]:
  matches.append({'i':i,'source':src,'target':translations[i],'file':'tools/swedish-tm/sv-transifex.po','context_check':'Exact city-name pair; Swedish place-name form checked for this map location.'})
(D/'tm-exact-matches-0400-0499.json').write_text(json.dumps(matches,ensure_ascii=False,indent=2)+'\n')
(D/'hunspell-input-0400-0499.txt').write_text('\n'.join(translations[i] for i in range(400,500))+'\n')
print('prepared',len(batch),'rows, context-appropriate exact TM hits',len(matches))
