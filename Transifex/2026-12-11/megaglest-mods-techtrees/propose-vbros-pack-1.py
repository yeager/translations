import json
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text());base=[r for r in rows if r['resource']=='vbros_pack_1' and not r['translated']]
T={
'vbros pack 1':'VBros-paket 1','explosives':'sprängämnen','gun powder':'krut','heated air':'uppvärmd luft','mortar':'mörsare','puckle':'Pucklekanon',
'artillery foundry':'artillerigjuteri','produce captain':'Skapa kapten','produce cannon':'Skapa kanon','produce grenader':'Skapa grenadjär','upgrade mortar':'Uppgradera mörsaren',
'upgrade puckle':'Uppgradera Pucklekanonen','balloon':'ballong','royal':'kunglig','balloon base':'ballongbas','produce balloon':'Skapa ballong','heat air':'Värm luften',
'produce infantryman':'Skapa infanterist','produce saberman':'Skapa sabelsoldat','led ball':'blyklot','captain':'kapten','loyal':'lojal','go on horse':'Sitt upp',
'loyalest':'lojalast','attack bayonet':'Bajonettanfall','colonist':'kolonist','build wagon':'Bygg en vagn','farm house':'bondgård','produce colonist':'Skapa kolonist',
'upgrade stables':'Uppgradera stallet','tax for wood':'Ta ut skatt på trä','tax for stone':'Ta ut skatt på sten','field hospital':'fältsjukhus','produce nurse':'Skapa sjuksköterska',
'fort':'fort','brave':'modig','frag grenade':'splittergranat','patrol':'Patrullera','infantryman':'infanterist','lookout tower':'utkikstorn','powder house':'krutförråd',
'research gun powder':'Forska i krut','research explosives':'Forska i sprängämnen','puckle gun':'Pucklekanon','saberman':'sabelsoldat','build puckle gun':'Bygg Pucklekanon',
'build mortar':'Bygg en mörsare','stone tax':'stenskatt','wagon worker':'vagnsarbetare','wood tax':'träskatt','canadians':'Kanadensare','dog training':'hundträning',
'train geese':'gåsträning','beaver':'bäver','canadian goose':'kanadagås','drop egg':'Lägg ett ägg','claw':'Klösa','cargo ship':'lastfartyg','dog sled':'hundsläde',
'produce hunter':'Skapa jägare','produce lumberjack':'Skapa skogshuggare','tame horses':'Tämj hästar','grisly bear':'grizzlybjörn','hunter':'jägare','igloo':'igloo',
'produce inuit man':'Skapa inuitisk man','inuit man':'inuitisk man','train geese command':'Träna gäss','summon grisly bear':'Kalla fram en grizzlybjörn',
'make dog sled':'Bygg en hundsläde','inuit woman':'inuitisk kvinna','iroquois warrior':'irokesisk krigare','lake':'sjö','produce seal':'Skapa säl',
'produce beaver':'Skapa bäver','produce canadian goose':'Skapa kanadagås','lumberjack':'skogshuggare','plant':'Plantera','maple tree':'lönn',
'produce r c m p man':'Skapa RCMP-polis','dog training command':'Träna hundar','outpost':'utpost','r c m p':'RCMP','seal':'säl','trading post':'handelsstation',
'befrind an iroquois warrior':'Bli vän med en irokesisk krigare','produce traper':'Skapa pälsjägare','produce inuit woman':'Skapa inuitisk kvinna','produce gold':'Skapa guld',
'upgrade gun powder':'Uppgradera krutet','traper':'pälsjägare','pirates':'Pirater','explode':'explosion','fortify':'befästning','sail':'segel','steel':'stål',
'upgrade sails':'Uppgradera seglen',
'air plat':'luftplattform','produce wind rider':'Skapa vindryttare','bomb man':'bombsoldat','buccaneer':'sjörövare','attack ground':'Anfall markmål','cabin':'hydda',
'research post':'Forskningspost','build cannon':'Bygg en kanon','build gun and cutlass man':'Skapa soldat med pistol och huggare','build bomb man':'Skapa bombsoldat',
'cutlass man':'huggarsoldat','scallywag':'sjörövarslyngel','privateer':'kapare','docks':'hamn','explosive barrel':'kruttunna','gun and cutlass man':'soldat med pistol och huggare',
'swashbucklin':'sabelsvingare','attack cutlass':'Anfall med huggare','attack gun':'Skjut med pistol','knife fighter':'knivkämpe','leanto':'skjul',
'produce knife fighter':'Skapa knivkämpe','produce pistol man':'Skapa pistolskytt','produce cutlass man':'Skapa huggarsoldat',
'produce shot gun man':'Skapa hagelgevärsskytt','long boat':'långbåt','pirate':'pirat','chop wood':'Hugg ved','pirate ship':'piratskepp',
'produce long boat':'Skapa långbåt','pistol man':'pistolskytt','post':'vaktpost','unload food':'Lasta av maten','produce pirate':'Skapa pirat',
'shack':'koja','upgrade steel':'Uppgradera stålet','upgrade explosives':'Uppgradera sprängämnen','shot gun man':'hagelgevärsskytt','hand out food':'Dela ut mat',
 'trade wood for gold':'Byt trä mot guld','treasure chest':'skattkista','wind rider':'vindryttare','western':'Vilda västern','sand root':'sandrot','upgrade gold':'Uppgradera guldet',
'produce banker':'Skapa bankir','banker':'bankir','boss':'Chef','research horses':'Forska i hästar','research sand root':'Forska i sandrot','cow boy':'cowboy',
'mount':'Sitt upp','explorer':'upptäcktsresande','magnify sun':'Förstora solen','gatling gun':'Gatlingkulspruta','shoot':'Skjut','jail':'fängelse',
'free out law':'Frige en laglös','lasso man':'lassokastare','mounted cow boy':'beriden cowboy','out law':'laglös person','swing led ball':'Svinga blyklot',
'saloon':'saloon','produce cow boy':'Skapa cowboy','produce lasso man':'Skapa lassokastare','shanty':'koja','sheriff':'sheriff','build gatling gun':'Bygg en Gatlingkulspruta',
'sheriffs office':'sheriffens kontor','produce sheriff':'Skapa sheriff','tree':'träd','produce vulture':'Skapa gam','tumble weed':'rullande ökenbuske','vulture':'gam','kill':'Döda'
}
overrides={
('UpgradeTypeName_train_geese','train geese'):'gåsträning',('CommandName_train_geese','train geese'):'Träna gäss',
('UpgradeTypeName_dog_training','dog training'):'hundträning',('CommandName_dog_training','dog training'):'Träna hundar',
('UpgradeTypeName_fortify','fortify'):'befästning',('CommandName_fortify','fortify'):'Befäst',
('CommandName_build_puckle_gun','build puckle gun'):'Bygg Pucklekanon',
('UnitTypeName_puckle_gun','puckle gun'):'Pucklekanon',
('UnitTypeName_reck','reck'):'skeppsvrak',
('UnitTypeName_puckle','puckle'):'Pucklekanon',('UpgradeTypeName_puckle','puckle'):'Pucklekanon',
('CommandName_boss','boss'):'Ledare',
('CommandName_attack_bayonet','attack bayonet'):'Anfall med bajonett',
('CommandName_frag_grenade','frag grenade'):'Kasta splittergranat',
('CommandName_produce_gold','produce gold'):'Utvinna guld',
('CommandName_swing_led_ball','swing led ball'):'Svinga ett blyklot',
('CommandName_free_out_law','free out law'):'Frige en laglös'
}
result={};missing=[]
for r in base:
 k,s=r['key'],r['source_forms'].get('other');v=overrides.get((k,s),T.get(s))
 if not v:missing.append((k,s))
 else:result[k+'\t'+s]=v
if missing:print('MISSING',json.dumps(missing,ensure_ascii=False,indent=2));raise SystemExit(2)
if len(result)!=len(base):raise SystemExit(f'count mismatch {len(result)} != {len(base)}')
(D/'proposal-vbros-pack-1.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'base_rows':len(base),'proposals':len(result),'unique_targets':len(set(result.values()))},ensure_ascii=False))
