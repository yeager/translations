import json
from pathlib import Path
D=Path('.')
rows=json.loads((D/'live-rows.json').read_text())
new_ids={x['id'] for base in ['tm-exact','main-first-160','main-next-160','main-third-160','megapack-first-160','megapack-second-160','last-64'] for x in json.loads((D/(base+'-proposal.json')).read_text())}
pending=[r for r in rows if r['translated'] and r['translation_id'] not in new_ids]
baseline_rows=json.loads((D/'existing-review-baseline.json').read_text()) if (D/'existing-review-baseline.json').exists() else rows
baseline={r['translation_id']:(r['target_forms'].get('other') or next(iter(r['target_forms'].values()),'')) for r in baseline_rows if r['translation_id']}
fixes={
# Loading screen hints
('hint43','Linux is the best operating system.. ever.. period :)'):'Linux är det bästa operativsystemet någonsin. Punkt slut :)',
('hint6','To defend from incoming enemies, use long-range combat units\nand fight behind your buildings and send your workers to repair them.'):'Försvara dig mot anfallande fiender med enheter med lång räckvidd.\nStrid bakom byggnaderna och skicka arbetarna att reparera dem.',
('hint15','Be sure to wait at least 10 minutes for a game in the lobby,\nby this you will get higher chance to meet other players.'):'Vänta minst tio minuter på att en match ska starta i lobbyn.\nDå ökar chansen att du hittar andra spelare.',
('hint28','You can now point your team members to a location on the map.\nHold down the #SetMarker# key and click on the mini map.'):'Markera en plats på kartan för dina lagkamrater.\nHåll ned tangenten #SetMarker# och klicka på minikartan.',
# Amazones scenario strings, identical in three difficulty resources
('Firstwave','Objective: Ladies in green.'):'Mål: Kvinnorna i grönt.',
('Secondwave','Objective: More Ladies.'):'Mål: Fler kvinnor.',
('Thirdwave','Objective: Probably too many ladies...'):'Mål: Kanske lite väl många kvinnor …',
('Lastwave','Objective: The final wave!!'):'Mål: Den sista vågen!',
# Capture the flag scenario
('Crisis','Red Alert!'):'Röd beredskap!',
('FlagForPlayer2','The flag for capture by green player.'):'Flaggan som den gröna spelaren ska fånga.',
('FlagForPlayer3','The flag for capture by blue player.'):'Flaggan som den blå spelaren ska fånga.',
('PlayerHeadHome',"You took the flag. Now bring it home and win! Your flag bearer is highlighted in your team color, don't let him die."):'Du tog flaggan. Ta hem den för att vinna! Flaggbäraren markeras med din lagfärg. Se till att flaggbäraren överlever.',
# Storming scenario: faction and unit names follow the translated Megapack labels
('Brief1','Help your Summoner attack all the enemy villages, she must survive.'):'Hjälp din åkallare att anfalla alla fiendebyar. Åkallaren måste överleva.',
('ObjectiveSouthWest','Objective: Destroy the south west Magic village, the Summoner must survive.'):'Mål: Förstör byn tillhörande fraktionen Magi i sydväst. Åkallaren måste överleva.',
('ObjectiveNorthEast','Objective: Destroy the north east Tech village, the Summoner must survive.'):'Mål: Förstör byn tillhörande fraktionen Teknik i nordöst. Åkallaren måste överleva.',
('ObjectiveSouthEast','Objective: Destroy the south east village, the Summoner must survive.'):'Mål: Förstör byn i sydöst. Åkallaren måste överleva.',
('BattlemageBrief','Battlemages are the core Magic warriors, they have powerful ranged attacks and also good speed and resistance.'):'Stridsmagiker är Magi-fraktionens främsta krigare. De har kraftfulla distansattacker och är både snabba och tåliga.',
# Basic tutorial: faction labels and exact UI command names
('WillBeUsingIndian','In this introduction, you command the indians. The indian faction fights with archers and simple weapons.'):'I den här introduktionen styr du indianerfraktionen. Indianerna strider med bågskyttar och enkla vapen.',
('NeedWorkers',"First we need a worker. To get one, left-click on the Mainteepee and start training your worker. To do so, use the 'Produce Worker' command by clicking on the worker icon."):'Först behöver vi en arbetare. Vänsterklicka på huvudtipin och börja skapa en arbetare. Använd kommandot ”Skapa arbetare” genom att klicka på arbetarens ikon.',
('ExampleWorker','For example, your worker has 600 HP, 0 leather armor and a view range of 9. His current state is "stop", so he is not doing anything.'):'Din arbetare har till exempel 600 HP, 0 läderpansar och en sikt på 9. Arbetaren står stilla och gör alltså ingenting.',
('ResourceInformation','By the way, the indian faction mostly needs gold and wood.'):'Indianerfraktionen behöver framför allt guld och trä.',
('ResourceInformation','Resource information is displayed at the top of the screen, the number on the left is the current amount, the number on the right is the storage capacity.'):'Resursinformationen visas längst upp på skärmen. Det vänstra talet visar den aktuella mängden och det högra visar lagringskapaciteten.',
# Basic tutorial, Tech faction
('NeedWorkers','To harvest resources you will need Workers. To produce some first select the Castle then use the "Produce Worker" command.'):'Du behöver arbetare för att samla in resurser. Välj slottet och använd kommandot ”Skapa arbetare” för att skapa dina första arbetare.',
('WillBeUsingTech','You are in command of the Tech faction, which uses medieval warriors and mechanical devices to fight.'):'Du styr fraktionen Teknik, som strider med medeltida krigare och mekaniska vapen.',
('TechResourceNeeds','The Tech faction usually needs a lot of Gold and Wood, and a bit of Stone.'):'Teknikfraktionen behöver oftast mycket guld och trä, men bara lite sten.',
('TechConsumesFood','Every unit in the Tech faction consumes Food. Without Food units will take damage and die. Food can be produced by farm animals. Animals are produced at the Farm.'):'Alla enheter i Teknikfraktionen förbrukar mat. Utan mat tar de skada och dör. Husdjur producerar mat. Du föder upp djuren på gården.',
('TechWarriorsAtBarracks','To defeat your enemy you will need some warriors, most Tech warriors are produced at the Barracks.'):'Du behöver krigare för att besegra fienden. De flesta krigare i Teknikfraktionen skapas i kasernen.',
('HowToBuildBarracks','To build a Barracks select a Worker, click on "Build Basic" > "Barracks" and then select a spot for the building.'):'Bygg en kasern genom att markera en arbetare, klicka på ”Bygg grundbyggnader” > ”Kasern” och sedan välja en plats för byggnaden.',
('SwordmanBrief','The basic Tech warrior is the Swordman, select the Barracks, then click on "Produce Swordman" to produce one. Make sure you have enough resources.'):'Teknikfraktionens grundläggande krigare är svärdsmannen. Välj kasernen och klicka på ”Skapa svärdsman”. Se till att du har tillräckligt med resurser.',
('ArcherBrief','Archers are the basic ranged unit of the Tech faction. They are also produced at the Barracks.'):'Bågskyttar är Teknikfraktionens grundläggande distansenheter. De skapas också i kasernen.',
# Advanced tutorial, Magic faction vocabulary and commands
('Promoting','Promoting Units'):'Uppgradera enheter',
('Summoning','Summoning'):'Åkallande',
('MagicBrief','You are in command of the Magic faction, which uses mages and summoned creatures to fight.'):'Du styr fraktionen Magi, som använder magiker och åkallade varelser i strid.',
('InitiateBrief','Initiates are the basic Magic unit, they can harvest resources and build structures.'):'Noviser är Magi-fraktionens grundläggande enhet. De kan samla in resurser och bygga strukturer.',
('EnergyBrief','Magic units usually need Energy to be produced, Energy is not consumed like Food, but it is only required when the unit is created. It is produced by Energy Sources.'):'Magiska enheter behöver oftast energi för att skapas. Energi förbrukas inte som mat utan krävs bara när enheten skapas. Energi produceras av energikällor.',
('SummonedUnitsBrief','The other way the Magic faction produces units is by summoning them. You will need a Summoner for this, they are produced at the Summoners Guild.'):'Fraktionen Magi kan också skapa enheter genom att åkalla dem. Då behöver du en åkallare, som skapas i Åkallargillet.',
('SummonerBrief','Summoners can create several types of creatures, the most basic one is the Daemon.'):'Åkallare kan skapa flera sorters varelser. Den enklaste är demonen.',
('DaemonBrief','Daemons are really weak but also very cheap, they are useful as basic melee warriors and are also good for scouting.'):'Demoner är mycket svaga men också billiga. De fungerar som enkla närstridskrigare och är bra för spaning.',
('OtherSummonedCreatures','Summoners can create more advanced creatures, like Ghost Armors and Dragons, however they require that you research the right upgrades.'):'Åkallare kan skapa mer avancerade varelser, som spökrustningar och drakar. Du måste först forska fram rätt uppgraderingar.',
('GhostArmorRequirements','Ghost Armors require the Ancient Summoning upgrade, that can be researched at the Summoners Guild.'):'Spökrustningar kräver uppgraderingen Forntida åkallan, som du kan forska fram i Åkallargillet.',
('GhostArmorBrief','Ghost Armors are a medium melee unit, useful to keep enemy warriors away from your Battlemages.'):'Spökrustningar är medelstarka närstridsenheter och kan hålla fiendens krigare borta från dina stridsmagiker.',
('RitualBrief','Initiates have a second build command, called Ritual, used to build advanced structures and also powerful creatures like the Golem. You will need a Library to access them.'):'Noviser har ett andra byggkommando som heter Ritual. Det används för att bygga avancerade strukturer och mäktiga varelser som golem. Du behöver ett bibliotek för att låsa upp dem.',
('ProduceSummoner','Objective: Build a Summoners Guild, then produce a Summoner.'):'Mål: Bygg ett åkallargille och skapa sedan en åkallare.',
('ProduceDaemon','Objective: Summon a Daemon.'):'Mål: Åkalla en demon.',
('ProduceGhostArmor','Objective: Research Ancient Summoning, then summon a Ghost Armor.'):'Mål: Forska fram Forntida åkallan och åkalla sedan en spökrustning.',
('ProduceGolem','Objective: Build Library and then use an Initiate to perform a ritual to build a Golem.'):'Mål: Bygg ett bibliotek och låt sedan en novis utföra en ritual för att skapa en golem.',
('DefeatEnemy','Objective: Build an army, locate and defeat your enemy.'):'Mål: Bygg en armé, hitta fienden och besegra den.'
}
review=[];changed=[];missing=[]
for r in pending:
 src=r['source_forms'].get('other') or next(iter(r['source_forms'].values()),'')
 old=baseline.get(r['translation_id']) or r['target_forms'].get('other') or next(iter(r['target_forms'].values()),'')
 new=fixes.get((r['key'],src),old)
 review.append({'id':r['translation_id'],'resource_id':r['resource_id'],'resource':r['resource'],'key':r['key'],'source':src,'before':old,'target_forms':{'other':new},'review_disposition':'corrected' if new!=old else 'confirmed','reviewed':r['reviewed']})
 if new!=old: changed.append(review[-1])
for k in fixes:
 if not any((r['key'],r['source_forms'].get('other') or next(iter(r['source_forms'].values()),''))==k for r in pending):missing.append(k)
if missing:raise SystemExit('Unused correction keys: '+repr(missing))
(D/'existing-review-proposal.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(D/'existing-corrections-proposal.json').write_text(json.dumps(changed,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':len(review),'confirmed':len(review)-len(changed),'corrections':len(changed),'corrections_by_resource':{n:sum(x['resource']==n for x in changed) for n in sorted(set(x['resource'] for x in changed))}},ensure_ascii=False))
for x in changed:print(f"{x['key']}: {x['before']!r} -> {x['target_forms']['other']!r}")
