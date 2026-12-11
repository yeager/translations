import json
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text());base=[r for r in rows if r['resource']=='vbros_pack_3' and not r['translated']]
def norm(s):return ' '.join(s.replace('_',' ').lower().split())
T={
'vbros pack 3':'VBros-paket 3','coins':'mynt','fish':'fisk','pieces':'pjäser','chess':'schack','advanced tactics':'avancerad taktik','castle attack':'rockadangrepp','queens':'damer','stone pieces':'stenpjäser','bishop':'löpare','promote to rook':'Förvandla till torn','castled rook':'torn efter rockad','upgrade castle attack':'Uppgradera rockadangreppet','upgrade chess':'Uppgradera schack','upgrade queens':'Uppgradera damerna','upgrade stone pieces':'Uppgradera stenpjäserna','produce pawn':'Skapa bonde','un castle':'Häv rockaden','upgrade tactics':'Uppgradera taktiken','upgrade advanced tactics':'Uppgradera avancerad taktik','promote to bishop':'Förvandla till löpare','pawn':'bonde','get piece':'Välj pjäs','promote to knight':'Förvandla till springare','piece':'pjäs','queen':'dam','rook':'torn','promote to queen':'Förvandla till dam',
'circus':'Cirkus','advanced acrobats':'avancerade akrobater','elephants':'elefanter','gorillas':'gorillor','one wheel':'enhjuling','acrobat':'akrobat','spin':'Snurra','do splitsy':'Gör en spagat','build trapeze':'Bygg en trapets','gorilla':'gorilla','hand':'medhjälpare','hot air ballon':'varmluftsballong','ball':'Kasta boll','hot air ballon bace':'bas för varmluftsballonger','produce hot air ballon':'Skapa varmluftsballong','ice cream booth':'glasskiosk','sell ice cream':'Sälj glass','ice cream eater':'glassätare','fly':'Flyg','ice cream eater':'glassätare','juggler':'jonglör','juggle':'Jonglera','main tent':'huvudtält','hire hand':'Anställ en medhjälpare','monkey':'apa','throw a nut':'Kasta en nöt','build gorilla':'Skapa gorilla','train elephant':'Träna elefanten','monkey cage':'apbur','produce monkey':'Skapa apa','one wheeler':'enhjulingsartist','show wagon':'cirkusvagn','produce juggler':'Skapa jonglör','produce one wheeler':'Skapa enhjulingsartist','produce stilt walker':'Skapa styltgångare','stage':'scen','upgrade advanced acrobats':'Uppgradera avancerade akrobater','upgrade one wheel':'Uppgradera enhjulingen','upgrade gorillas':'Uppgradera gorillorna','get some elephants':'Skaffa några elefanter','produce acrobat':'Skapa akrobat','stilt walker':'styltgångare','kick':'Sparka','trapeze':'trapets','jump':'Hoppa',
'mario':'Mario','bulet bill':'Bullet Bill','clouds':'moln','fire n feet':'eld och fötter','hammers':'hammare','sharp shells':'vassa skal','big drooga':'stor Drooga','bonus block':'bonusblock','produce sledge bro':'Skapa släggbrorsa','upgrade fire n feet':'Uppgradera eld och fötter','upgrade sharp shells':'Uppgradera de vassa skalen','produce a mario':'Skapa Mario','cloud':'moln','coin':'mynt','flying goomba':'flygande Goomba','goomba':'Goomba','sad':'ledsen','fat':'tjock','koopa':'Koopa','green':'grön','happy':'glad','go in shell':'Gå in i skalet','koopa shell':'Koopa-skal','hard':'hård','go out of shell':'Gå ut ur skalet','get a coin':'Hämta ett mynt','produce cloud':'Skapa moln','produce flying goomba':'Skapa flygande Goomba','phanto tree':'Phanto-träd','pipe':'rör','upgrade bulet bill':'Uppgradera Bullet Bill','upgrade clouds':'Uppgradera molnen','upgrade hammers':'Uppgradera hamrarna','shroom hut':'svamphydda','produce koopa':'Skapa Koopa','produce goomba':'Skapa Goomba','produce spikey':'Skapa Spikey','produce small drooga':'Skapa liten Drooga','sledge bro':'släggbrorsa','small drooga':'liten Drooga','hot':'het','firey':'eldig','spikey':'Spikey','smart':'smart','spikey shell':'Spikey-skal',
'penguin':'Pingvinerna','emperors':'kejsarpingviner','ice':'is','penguin skin':'pingvinskinn','skis':'skidor','snow balls':'snöbollar','weels':'hjul','wings':'vingar','bucket penguin':'hinkpingvin','ubuntu':'Ubuntu','emperor penguin':'kejsarpingvin','fishy':'fiskig','attack fish':'Anfall fiskar','fishing hole':'fiskehål','cach a fish':'Fånga en fisk','research ice':'Forska i is','ice block':'isblock','get skis':'Skaffa skidor','harden snow balls':'Gör snöbollarna hårdare','upgrade penguin skin':'Uppgradera pingvinskinnet','icicle penguin':'istappspingvin','medic penguin':'sjukvårdspingvin','military bace':'militärbas','produce plane':'Skapa flygplan','plane':'flygplan','fighter':'jaktplan','research igloo':'forskningsigloo','produce medic penguin':'Skapa sjukvårdspingvin','research wings':'Forska i vingar','research weels':'Forska i hjul','enable emperor growth':'Aktivera kejsarpingvinernas tillväxt','ski penguin':'skidpingvin','snow ball penguin':'snöbollspingvin','grow to emperor penguin':'Utvecklas till kejsarpingvin','snow fort':'snöfort','snow tower':'snötorn','strong penguin':'stark pingvin','produce bucket penguin':'Skapa hinkpingvin','produce snow ball penguin':'Skapa snöbollspingvin','produce icicle penguin':'Skapa istappspingvin','produce ski penguin':'Skapa skidpingvin','build ice block':'Bygg ett isblock','build snow fort':'Bygg ett snöfort','make a snow ball':'Gör en snöboll'}
overrides={
('UnitTypeName_bishop','bishop'):'löpare',
('UpgradeTypeName_castle_attack','castle_attack'):'angrepp på rockadställning',
('UnitTypeName_hot_air_ballon','hot air ballon'):'varmluftsballong',
('UnitTypeName_hot_air_ballon_bace','hot air ballon bace'):'varmluftsballongsbas',
('CommandName_produce_hot_air_ballon','produce hot air ballon'):'Skapa varmluftsballong',
('UnitTypeName_one_wheeler','one wheeler'):'enhjulingsartist',
('CommandName_produce_one_wheeler','produce one wheeler'):'Skapa enhjulingsartist',
('UnitTypeName_mario','mario'):'Mario',
('CommandName_produce_a_mario','produce a mario'):'Skapa Mario',
('CommandName_upgrade_bulet_bill','upgrade bulet bill'):'Uppgradera Bullet Bill',
('UnitTypeName_koopa_shell','koopa shell'):'Koopa-skal',
('UnitTypeName_spikey_shell','spikey shell'):'Spikey-skal',
('UnitTypeName_research_igloo','research igloo'):'forskningsigloo',
('LevelName_fighter','fighter'):'jaktplan',
('UnitTypeName_military_bace','military bace'):'militärbas',
('CommandName_attack_fish','attack fish'):'Anfall med fisk',
('CommandName_un_castle','un castle'):'Häv rockaden',
('CommandName_get_piece','get piece'):'Välj pjäs',
}
result={};missing=[]
for r in base:
 k,s=r['key'],r['source_forms'].get('other');v=overrides.get((k,s),T.get(norm(s)))
 if not v:missing.append((k,s,norm(s)))
 else:result[k+'\t'+s]=v
if missing:print('MISSING',json.dumps(missing,ensure_ascii=False,indent=2));raise SystemExit(2)
if len(result)!=len(base):raise SystemExit(f'count mismatch {len(result)} != {len(base)}')
(D/'proposal-vbros-pack-3.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'base_rows':len(base),'proposals':len(result),'unique_targets':len(set(result.values()))},ensure_ascii=False))
