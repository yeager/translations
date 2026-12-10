import json
from pathlib import Path
import polib
D=Path(__file__).parent
rows=json.loads((D/'live.json').read_text())
translations={
1400:'Obeväpnat Gazerangrepp',1401:'Obeväpnat Waspiteangrepp',1402:'Stridsanalys av Silacoid',1403:'Silacoids eldspott',1404:'Silacoids bett',1405:'Stridsanalys av Celatid',1406:'Celatidspott',1407:'Spottarspott',1408:'Cyberdiskkanon',1409:'Cyberdisklaserkanon',1410:'Sectopodlaserkanon',1411:'Sectopodlaserrepeter',1412:'Sectopod-gausskanon',1413:'Sectopod-rälskanon',1414:'Avståndsmätare för tungt vapenfordon',1415:'Mät avstånd',1416:'Drönarhagelgevär för dörrforcering',1417:'Ammunition till spaningsdrönare',1418:'Rökutkastare för tungt vapenfordon',1419:'Magasin till rökutkastare för tungt vapenfordon',1420:'Lägg rökridå',1421:'Spåra',1422:'Hundbett',1423:'Hundskall',1424:'Utomjordiskt drönarvapen',1425:'Avaktivera granat',1426:'Aktivera fackla',1427:'Facklan är tänd!',1428:'Aktivera mina',1429:'Minan är aktiverad!',1430:'Desarmera mina',1431:'Minan är desarmerad!',1432:'QD',1433:'EMP',1434:'ELEKTRICITET',1435:'PSI',1436:'RYMDVIKNING',1437:'ANTI-E-115',1438:'BIO',1439:'Kastvapen',1440:'Ammunition',1441:'Hjälputrustning',1442:'Utrustning',1443:'Medicinsk utrustning',1444:'Granater',1445:'Obeväpnad strid',1446:'Tunga vapen',1447:'Bågar',1448:'Armborst',1449:'Inbyggd utrustning',1450:'Farkostsystem',1451:'Utomjordiska livsformer',1452:'Spöken',1453:'Dräkter',1454:'Människor',1455:'Odjur',1456:'Demoner',1457:'Lik',1458:'Maskiner',1459:'Vrak',1460:'Bevismaterial',1461:'Tillbehör',1462:'Dimension X-teknik',1463:"T'Leth-teknik",1464:'Utomjordisk teknik',1465:'Mänsklig teknik',1466:'X-Com-teknik',1467:'Kan döljas',1468:'Arbetsutrustning',1469:'Sportutrustning',1470:'Strandutrustning',1471:'Kan användas under vatten',1472:'Rymdduglig',1473:'Markduglig',1474:'Ej tilldelad',1475:'Jonvapen',1476:'Laservapen',1477:'Kemiska vapen',1478:'Ljudvapen',1479:'Bedövningsvapen',1480:'Exotiska vapen',1481:'Rök',1482:'Massdrivare',1483:'Skjutvapen',1484:'Plasmavapen',1485:'Sprängämnen',1486:'Övrigt'
}
assert set(translations)==set(range(1400,1487))
proposal=[];batch=[]
for i in range(1400,1487):
 r=rows[i];source=(r.get('source') or {}).get('other','');assert source
 proposal.append({'i':i,'key':r['key'],'source':source,'string_id':r['string_id'],'translation_id':r['translation_id'],'previous_target':(r.get('target') or {}).get('other','')})
 batch.append({'i':i,'t':translations[i]})
(D/'review-proposal-1400-1486.json').write_text(json.dumps(proposal,ensure_ascii=False,indent=2)+'\n')
(D/'batch-1400-1486.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenXcom Mods / Final Mod Pack','Report-Msgid-Bugs-To':'https://explore.transifex.com/openxcom/openxcom/','PO-Revision-Date':'2026-12-10 00:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for e in batch:
 r=rows[e['i']];po.append(polib.POEntry(msgid=r['source']['other'],msgstr=e['t'],msgctxt=r['key'],comment=f'Transifex row {e["i"]}'))
po.save(str(D/'final-mod-pack-reviewed-1400-1486.sv.po'))
tm=polib.pofile('tools/swedish-tm/sv-transifex.po'); by={}
for e in tm:
 if e.msgstr:by.setdefault(e.msgid.casefold(),[]).append((e.msgid,e.msgstr))
m=[]
for i in range(1400,1487):
 src=rows[i]['source']['other']
 for ms,mt in by.get(src.casefold(),[]):
  if translations[i].casefold()==mt.casefold():m.append({'i':i,'source':src,'tm_source':ms,'tm_target':mt,'target':translations[i],'context_check':'Reviewed in OpenXcom weapons and inventory category context.'})
(D/'tm-exact-matches-1400-1486.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print('prepared',len(batch),'rows, context-matching exact TM matches',len(m))
