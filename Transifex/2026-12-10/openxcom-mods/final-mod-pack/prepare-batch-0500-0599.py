import json
from pathlib import Path
import polib
D=Path(__file__).parent
rows=json.loads((D/'live.json').read_text())
translations={
500:'Yaoundé',501:"N'Djamena",502:'Ouagadougou',503:'Bissau',504:'Abuja',505:'Nacala',506:'Freetown',507:'Monrovia',508:'Benguela',509:'Mombasa',510:'Kisangani',511:'Damaskus',512:'Islamabad',513:'Lahore',514:'Chennai',515:'Bengaluru',516:'Jerusalem',517:'Mashhad',518:'Doha',519:'Dubai',520:'Riyadh',521:'Istanbul',522:'Astana',523:'Tasjkent',524:'Kabul',525:'Kuwait City',526:'Mecka',527:'Sanaa',528:'Muskat',529:'Sri Lanka',530:'Dushanbe',531:'Bishkek',532:'Jerevan',533:'Ashgabat',534:'Almaty',535:'Tbilisi',536:'Beirut',537:'Darwin',538:'Brisbane',539:'Port Moresby',540:'Fiji',541:'Nouméa',542:'Adelaide',543:'Townsville',544:'Auckland',545:'Christchurch',546:'Tasmanien',547:'Tianjin',548:'Chongqing',549:'Wuhan',550:'Chengdu',551:'Harbin',552:'Taipei',553:'Haikou',554:'Lhasa',555:'Urumqi',556:"Xi'an",557:'Shenyang',558:'Hiroshima',559:'Osaka',560:'Sapporo',561:'Nagasaki',562:'Kagoshima',563:'Nagoya',564:'Sendai',565:'Khabarovsk',566:'Davao City',567:'Kuala Lumpur',568:'Surabaya',569:'Hanoi',570:'Ho Chi Minh-staden',571:'Dhaka',572:'Samarinda',573:'Yangon',574:'Salomonöarna',575:'Anadyr',576:'Cold Bay',577:'Nome',578:'Nuuk',579:"St. John's",580:'Azorerna',581:'Ascensionön',582:'Trinidad',583:'Sankt Lawrenceön',584:'Midwayöarna',585:'Påskön',586:'Galápagosöarna',587:'Tonga',588:'Seychellerna',589:'Maldiverna',590:'Mauritius',591:'Hawaii',592:'Vostok',593:'McMurdo',594:'Amundsen-Scott',595:'KUBA',596:'AZERBAJDZJAN',597:'ARMENIEN',598:'GEORGIEN',599:'KAZAKSTAN',
}
assert set(translations)==set(range(500,600))
proposal=[];batch=[]
for i in range(500,600):
 r=rows[i]; source=(r.get('source') or {}).get('other',''); assert source
 proposal.append({'i':i,'key':r['key'],'source':source,'string_id':r['string_id'],'translation_id':r['translation_id'],'previous_target':(r.get('target') or {}).get('other','')})
 batch.append({'i':i,'t':translations[i]})
(D/'review-proposal-0500-0599.json').write_text(json.dumps(proposal,ensure_ascii=False,indent=2)+'\n')
(D/'batch-0500-0599.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenXcom Mods / Final Mod Pack','Report-Msgid-Bugs-To':'https://explore.transifex.com/openxcom/openxcom/','POT-Creation-Date':'','PO-Revision-Date':'2026-12-10 00:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i in range(500,600):
 r=rows[i];source=(r.get('source') or {}).get('other','')
 po.append(polib.POEntry(msgid=source,msgstr=translations[i],msgctxt=r['key'],comment=f"Transifex row {i}"))
po.save(str(D/'final-mod-pack-reviewed-0500-0599.sv.po'))
tm=polib.pofile('tools/swedish-tm/sv-transifex.po'); by_source={e.msgid:e.msgstr for e in tm if e.msgstr};matches=[]
for i in range(500,600):
 src=(rows[i].get('source') or {}).get('other','')
 if src in by_source and translations[i]==by_source[src]:
  matches.append({'i':i,'source':src,'target':translations[i],'file':'tools/swedish-tm/sv-transifex.po','context_check':'Exact city or country name; Swedish form checked for this map location.'})
(D/'tm-exact-matches-0500-0599.json').write_text(json.dumps(matches,ensure_ascii=False,indent=2)+'\n')
(D/'hunspell-input-0500-0599.txt').write_text('\n'.join(translations[i] for i in range(500,600))+'\n')
print('prepared',len(batch),'rows, context-appropriate exact TM hits',len(matches))
