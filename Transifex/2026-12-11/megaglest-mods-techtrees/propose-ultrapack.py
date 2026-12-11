import json
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text())
base=[r for r in rows if r['resource']=='ultrapack' and not r['translated']]
T={
'ultrapack':'Ultrapack','hide':'hud','venom':'gift','batter':'slag','instant':'direktskada','water':'vatten','africans':'Afrikanska folk',
'advanced structures':'avancerade byggnader','animal training':'djurträning','monkey training':'apträning','strengthen wepons':'vapenförstärkning',
'advanced hut':'avancerad hydda','produce engineer':'Skapa ingenjör','produce chimpanzee trainer':'Skapa schimpanstränare','produce muziwenkosi':'Skapa Muziwenkosi',
'upgrade strengthen wepons':'Förbättra vapnen','upgrade advanced structures':'Uppgradera byggnaderna','bamboo hut':'bambuhydda','produce dart thrower':'Skapa pilkastare',
'produce clubman':'Skapa klubbkämpe','upgrade wood':'Uppgradera trä','barn':'lada','produce gazelle':'Skapa gasell','big wall':'stor mur',
'chimpanzee':'schimpans','chimpanzee trainer':'schimpanstränare','produce chimpanzee':'Skapa schimpans','throw spear':'Kasta spjut',
'research monkey training':'Forska i apträning','clubman':'klubbkämpe','crocodile rider':'krokodilryttare','dangerous':'farlig','dart thrower':'pilkastare',
'spiffy':'snygg','elephant rider':'elefantryttare','gaurd tower':'vakttorn','gazelle':'gasell','lion rider':'lejonryttare','mudhut':'lerhydda',
'muziwenkosi':'Muziwenkosi','freeze enemys':'Frys fiender','small wall':'liten mur','spear launcher':'spjutkastare','toucan':'tukan',
' training hut':'träningshydda','produce toucan':'Skapa tukan','produce crocodile rider':'Skapa krokodilryttare','produce lion rider':'Skapa lejonryttare',
'produce elephant rider':'Skapa elefantryttare','upgrade animal training':'Uppgradera djurträningen','aztec':'Azteker','advanced weapons':'avancerade vapen',
'darts':'blåsrörspilar','feathers':'fjädrar','huehueteotl':'Huehueteotl','shields':'sköldar','tonatiuh':'Tonatiuh','wood weapons':'trävapen',
'strong':'stark','forceful':'kraftfull','intimidating':'skräckinjagande','champion':'mästare','amazon':'amason','army hut':'arméhydda',
'produce blow pipe man':'Skapa blåsrörsskytt','produce club fighter':'Skapa klubbkämpe','produce shielded warrior':'Skapa sköldkrigare',
'produce tepoztopilli man':'Skapa tepoztopillikrigare','upgrade wood weapons':'Uppgradera trävapnen','upgrade darts':'Uppgradera blåsrörspilarna',
'blow pipe man':'blåsrörsskytt','calmecac':'Calmecac','produce eagle warrior':'Skapa örnkrigare','produce jaguar warrior':'Skapa jaguarkrigare',
'upgrade shields':'Uppgradera sköldarna','upgrade advanced weapons':'Uppgradera vapnen','chinampa':'chinampa','club fighter':'klubbkämpe','coatl':'Coatl',
'quetzal':'Quetzal','attack fire':'Eldattack','eagle warrior':'örnkrigare','jaguar warrior':'jaguarkrigare','king':'kung','turn to stone':'Förvandla till sten',
'attack stone':'Stenattack','attack of tonatiuh':'Tonatiuhs anfall','attack of tlaloc':'Tlalocs anfall','produce coatl':'Skapa Coatl',
'enhance coatl feathers':'Förstärk Coatls fjädrar','shielded warrior':'sköldkrigare','killer':'mördare','snake statue':'ormstaty',
'produce king':'Skapa kung','upgrade tonatiuh':'Uppgradera Tonatiuh','upgrade huehueteotl':'Uppgradera Huehueteotl',
'tepoztopilli man':'tepoztopillikrigare','promote to shielded warrior':'Befordra till sköldkrigare','crusaders':'Korsfarare',
'advanced masonry':'avancerat murverk','advanced points':'förbättrade vapenspetsar','hollies':'heliga ting','king hood':'kungadöme','siege tactics':'belägringstaktik',
'armory':'vapenförråd','upgrade advanced points':'Förbättra vapenspetsarna','ballista tower':'ballistatorn','produce foot soldier':'Skapa fotsoldat',
'produce mantlet':'Skapa stormsköld','produce lancer':'Skapa lansryttare','produce knight':'Skapa riddare','make trebuchet':'Skapa blida','cathedral':'katedral',
'produce monk':'Skapa munk','research siege tactics':'Forska i belägringstaktik','research king hood':'Forska i kungadöme',
'research hollies':'Forska i heliga ting','upgrade to ballista tower':'Uppgradera till ballistatorn','falcon':'falk','sell farmer wood':'Sälj bonden för trä',
'foot soldier':'fotsoldat','produce peasant':'Skapa bonde','produce maid':'Skapa tjänarinna','produce pope':'Skapa påve','produce richard':'Skapa Richard',
'research advanced masonry':'Forska i avancerat murverk','gold wood':'guld och trä','knight':'riddare','lance man':'lansbärare','make knight':'Skapa riddare',
'maid':'tjänarinna','pick up sticks':'Plocka upp pinnar','mantlet':'stormsköld','monk':'munk','train falcon':'Träna falk','train to templar':'Träna till tempelriddare',
'peasant':'bonde','pope':'påve','display rood':'Visa krucifix','richard':'Richard','attack of rage':'Raserianfall','power slash':'Kraftfullt hugg',
'siege machine':'belägringsmaskin','stronghold':'fäste','reinforce stronghold':'Förstärk fästet','templar':'tempelriddare','trebuchet':'blida','well':'brunn',
'build windmill over well':'Bygg en väderkvarn på brunnen','windmill':'väderkvarn','dark knights':'Mörka riddare','horses':'hästar','knighthood':'ridderskap',
'oil':'olja','train bats':'Träna fladdermöss','bat':'fladdermus','vampire':'vampyr','bull pen':'tjurhage','train horses':'Träna hästar','buzau':'Buzau',
'produce shadow rider':'Skapa skuggaryttare','get oil':'Hämta olja','cave':'grotta','produce bat':'Skapa fladdermus','produce spider':'Skapa spindel',
'research hide':'Forska i skinnrustning','dark knight':'mörk riddare','dark':'Mörker','call reinforcements':'Kalla in förstärkningar',
'fire swordsman':'eldsvärdsman','kochi camp':'Kochiläger','produce spear thrower':'Skapa spjutkastare','produce dark knight':'Skapa mörk riddare',
'servant':'tjänare','shadow rider':'skuggaryttare','evil':'ond','mad':'galen','poisonous':'giftig','produce firey sword man':'Skapa eldsvärdsman',
'upgrade knighthood':'Uppgradera ridderskapet','torch':'fackla','research flame':'Forska i eldmagi','watch tower':'vakttorn','training hut':'träningshydda','attack spears':'Spjutattack',
'attack oil':'Oljeattack','bullfood':'tjurfoder','iron advanced':'avancerat järn','bigtent':'stortält','produce firegolem':'Skapa eldgolem',
'research iron advanced':'Forska i avancerat järn','firegolem':'eldgolem','horsefarm':'hästgård','mainteepee':'huvudtipi',
'research bullfood':'Forska i tjurfoder','roundtent':'rundtält','drake rider':'drakryttare','summon drake':'Åkalla drake','med':'mjöd',
'promote to battleaxe':'Befordra till bersärk med stridsyxa','battleaxe berzerk':'stridsyxebersärk','produce thrull':'Skapa träl','flyingvalkyrie':'flygande valkyria',
'med bar':'mjödbar','research med':'Forska i mjöd','mistletree':'mistelträd','promote to spearman':'Befordra till spjutbärare',
'spearman berzerk':'spjutbärarbersärk','promote to swordman':'Befordra till svärdsman','swordman berzerk':'svärdsmansbersärk',
'thortotem':'Thors totempåle','thrull':'träl','produce flyingvalkyrie':'Skapa flygande valkyria','sonrab':'Sonrab','produce servant':'Skapa tjänare','spear thrower':'spjutkastare','attack spear':'Spjutattack','spider':'spindel','saxons':'Saxare','arrows':'pilar',
'bird training':'fågelträning','fire':'eld','strength':'styrka','tactics':'taktik','wooden structures':'träbyggnader',
'armoured mace man':'pansrad kämpe med stridsklubba','bone house':'benhus','produce strong man':'Skapa stark kämpe','produce eadwacer':'Skapa Eadwacer',
'upgrade arrows':'Uppgradera pilarna','research strength':'Forska i styrka','bonfire':'brasa','research workings of fire':'Forska i eldens egenskaper',
'research wooden structures':'Forska i träbyggnader','butchers shop':'slakteri','buy meat':'Köp kött','eadwacer':'Eadwacer',
'strengthen troops':'Stärk trupperna','power axe':'Kraftyxa','fire launcher':'eldkastare','level1':'nivå 1','level2':'nivå 2','level3':'nivå 3',
'level4':'nivå 4','level5':'nivå 5','level6':'nivå 6','cease fire completely':'Avbryt eldgivningen helt','guarding post':'vaktpost',
'hunters tent':'jägarnas tält','produce mace man':'Skapa stridsklubbsman','research tactics':'Forska i taktik','large raven':'stor korp',
'mace man':'stridsklubbsman','put on armour':'Ta på rustningen','meat':'kött','mounted archer':'beriden bågskytt','raven':'korp','grow':'Odla',
'shielded spearman':'sköldbärande spjutman','get armour and sheild':'Hämta rustning och sköld','make a torch':'Gör en fackla',
'strong man':'stark kämpe','torch man':'fackelbärare','produce mounted archer':'Skapa beriden bågskytt','produce battering ram':'Skapa murbräcka',
' train a raven':'Träna en korp','research bird training':'Forska i fågelträning'
}
# Correct entries where identical source strings have different meanings by key.
key_overrides={
('ArmorTypeName_hide','hide'):'hud',('UpgradeTypeName_hide','hide'):'skinnrustning',
('CommandName_train_bats','train bats'):'Träna fladdermöss',('UpgradeTypeName_train_bats','train bats'):'fladdermusträning',
('CommandName_build_windmill_over_well','build windmill over well'):'Bygg en väderkvarn på brunnen',
('CommandName_train_a_raven','train a raven'):'Träna en korp'
}
missing=[]; bad=[]; result={}
for r in base:
 k=r['key'];s=r['source_forms'].get('other')
 v=key_overrides.get((k,s),T.get(s))
 if not v: missing.append((k,s))
 else: result[k+'\t'+s]=v
if missing:
 print('MISSING',json.dumps(missing,ensure_ascii=False,indent=2)); raise SystemExit(2)
if len(result)!=len(base): raise SystemExit(f'count mismatch {len(result)} != {len(base)}')
(D/'proposal-ultrapack.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'base_rows':len(base),'proposals':len(result),'unique_targets':len(set(result.values()))},ensure_ascii=False))
