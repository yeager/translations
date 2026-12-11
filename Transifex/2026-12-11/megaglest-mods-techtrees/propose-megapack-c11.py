import json
from pathlib import Path
D=Path(__file__).parent
RESOURCE='megapack_c1.1 - not official version, with language corrections'
rows=json.loads((D/'live-rows.json').read_text());base=[r for r in rows if r['resource']==RESOURCE and not r['translated']]
def norm(s):return ' '.join(s.replace('_',' ').replace('-',' ').lower().split())
T={
'megapack c1.1':'MegaPack c1.1',
'fast priests production':'Snabbare prästproduktion','power of ra':'Ras kraft','sacred ibis':'helig ibis','sacred scarab':'helig skarabé','strength spears':'starkare spjut','anti air pyramid':'luftvärnspyramid','attack inactive':'Anfall: inaktivt','attack active':'Anfall: aktivt','anubis warrior':'Anubiskrigare','desert camp':'ökenläger','spears thrower man':'spjutkastare','strengthen spears':'Förstärk spjuten','speed up priests production':'Öka prästproduktionen','to heal':'Läk','pray for mummy':'Kalla fram en mumie','pray for anubis warrior':'Kalla fram en Anubiskrigare','ice nova':'Isnova','dung attack':'Dyngattack','gold or stone mining':'Bryt guld eller sten','wood harvesting':'Samla in trä','poison shot':'Giftprojektil','research sacred scarab':'Forska i helig skarabé','research sacred ibis':'Forska i helig ibis','research power of ra':'Forska i Ras kraft',
'advanced iron':'avancerat järn','axe indian':'yxkämpe från Nordamerikas urfolk','axe thrower':'yxkastare','big tent':'stort tält','stick fighter':'käppkämpe','fire golem':'eldgolem','research iron':'Forska i järn','research advanced iron':'Forska i avancerat järn','fire archer':'eldbågskytt','main teepee':'huvudtipi','round tent':'runt tält','research training field':'Forska i träningsfältet','pray for thunderbird':'Kalla fram åskfågeln','build beehive':'Bygg en bikupa','research petroleum':'Forska i petroleum',
'ancient summoning':'forntida åkallan','condensed energy':'kondenserad energi','dragon call':'drakinkallelse','golem with power':'kraftgolem','hell gate':'helvetesport','sharp magic':'skärpt magi','angry dragon':'arg drake','static fire':'stationär eld','archmages tower':'ärkemagikerns torn','research dragon call':'Forska i drakinkallelse','research golem with power':'Forska i kraftgolem','fire bolt':'Eldblixt','promote to archmage':'Befordra till ärkemagiker','draco rider':'drakryttare','fire breath':'Andas eld','promote to angry dragon':'Befordra till arg drake','energy source':'energikälla','ghost armor':'spökrustning','promote to power golem':'Befordra till kraftgolem','rituals':'ritualer','promote to battlemage':'Befordra till stridsmagiker','energy condensation':'energikondensering','magic sharpening':'skärpt magi','research hell gate':'Forska i helvetesporten','mages tower':'magitorn','power golem':'kraftgolem','summon daemon':'Åkalla en demon','summon ghost armor':'Åkalla en spökrustning','summon dragon':'Åkalla en drake','transform to draco rider':'Förvandla till drakryttare','summoners guild':'besvärjarnas gille','research ancient summoning':'Forska i forntida åkallan','tower of souls':'själarnas torn','wicker behemoth':'flätad koloss','transform to behemoth':'Förvandla till flätad koloss',
'holy valkyrie':'helig valkyria','promote to battleaxe berserk':'Befordra till bärsärk med stridsyxa','battleaxe berserk':'bärsärk med stridsyxa','blacksmith shop':'smedja','upgrade arrows':'Uppgradera pilarna','bone tent':'bentält','attack arrow':'Skjut en pil','cudgel lady':'kvinna med träklubba','flying valkyrie':'flygande valkyria','mead bar':'mjödservering','research mead':'Forska i mjöd','mistletoe tree':'mistelträd','research root':'Forska i roten','wild sow':'vildsvinssugga','promote to spearman berserk':'Befordra till bärsärk med spjut','spearman berserk':'bärsärk med spjut','promote to swordsman berserk':'Befordra till bärsärk med svärd','swordsman berserk':'bärsärk med svärd','thor totem':'Tors totem','transform to thor':'Förvandla till Tor','research holy valkyrie':'Forska i helig valkyria','to attack air':'Anfall luftmål','corn and wicker':'korn och flätverk','magic level 1':'maginivå 1','magic level 2':'maginivå 2','upgrade weapons':'Uppgradera vapnen','upgrade nails':'Uppgradera spikarna','upgrade shields':'Uppgradera sköldarna','elephant cage':'elefantbur','research corn and wicker':'Forska i korn och flätverk','flying carpet':'flygande matta','magic attack':'Magiskt anfall','build snake basket':'Bygg en ormkorg','snake basket':'ormkorg','research 1 magic level':'Forska i maginivå 1','research 2 magic level':'Forska i maginivå 2',
'advanced architecture':'avancerad arkitektur','large shields':'stora sköldar','sharp points':'vassa spetsar','strength armor':'starkare rustning','strength swords':'starkare svärd','the favor of jupiter':'Jupiters gunst','the favor of mars':'Mars gunst','the favor of minerva':'Minervas gunst','promote to fire archer':'Befordra till eldbågskytt','axe man':'yxkämpe','battering ram':'murbräcka','to attack land':'Anfall markmål','strengthen swords':'Förstärk svärden','sharpen points':'Vässa spetsarna','strengthen armor':'Förstärk rustningen','enlarge shields':'Förstora sköldarna','fire ball':'Eldklot','promote to tribune':'Befordra till tribun','eagle pillar':'örnpelare','gladiators school':'gladiatorskola','guard tower':'vakttorn','military camp':'militärläger','turtle formation':'sköldpaddsformation','wartime mechanic':'krigsmekaniker','upgrade architecture':'Uppgradera arkitekturen','research formations':'Forska i formationer','blessing of mars':'Välsignelse från Mars','blessing of jupiter':'Välsignelse från Jupiter','blessing of minerva':'Välsignelse från Minerva','training camp':'träningsläger','transform to catapult':'Förvandla till katapult','transform to battering ram':'Förvandla till murbräcka','transform to ballista':'Förvandla till ballista','blade weapons':'eggsvapen','piercing weapons':'stickvapen','shields level 1':'sköldar nivå 1','shields level 2':'sköldar nivå 2','anti air ballista':'luftvärnsballista','battle machine':'stridsmaskin','upgrade blade weapons':'Uppgradera eggsvapnen','upgrade piercing weapons':'Uppgradera stickvapnen','defense tower':'försvarstorn','fire arrow':'eldpil','promote to guard':'Befordra till väktare','build advanced b.':'Bygg en avancerad byggnad','gold mining':'Bryt guld','transform to battle machine':'Förvandla till stridsmaskin','transform to anti air ballista':'Förvandla till luftvärnsballista','technicians workshop':'teknikerns verkstad','research advanced architecture':'Forska i avancerad arkitektur','research robotics':'Forska i robotteknik','egyptians':'Egyptierna','indians':'Nordamerikanska urfolk','cattle food':'boskapsfoder','bison':'bisonoxe','research cattle food':'Forska i boskapsfoder','magicians':'Magikerna','persians':'Perserna','techs':'Teknikerna'}
overrides={
('CommandName_attack_-_inactive','attack_-_inactive'):'Anfall: inaktivt',
('CommandName_attack_-_active','attack_-_active'):'Anfall: aktivt',
('CommandName_axe_indian','axe_indian'):'Yxkämpe från Nordamerikas urfolk',
('CommandName_bison','bison'):'Bisonoxe',
('UnitTypeName_bison','bison'):'bisonoxe',
('CommandName_flying_carpet','flying_carpet'):'Flyg med mattan',
('UnitTypeName_archmages_tower','archmages_tower'):'ärkemagikerns torn',
('CommandName_static_fire','static_fire'):'Stationär eld',
('CommandName_to_heal','to_heal'):'Läk',
('UnitTypeName_technicians_workshop','technicians_workshop'):'teknikerns verkstad',
('CommandName_build_advanced_b.','build_advanced_b.'):'Bygg en avancerad byggnad',
('CommandName_spears_thrower_man','spears_thrower_man'):'Spjutkastare',
('CommandName_spears_thrower_man','spears_thrower_man'):'Spjutkastare',
('CommandName_blessing_of_mars','blessing_of_mars'):'Välsignelse från Mars',
('UnitTypeName_cudgel_lady','cudgel_lady'):'kvinna med träklubba',
('CommandName_cudgel_lady','cudgel_lady'):'Kvinna med träklubba',
('UnitTypeName_cudgel_lady','cudgel_lady'):'kvinna med träklubba',
('CommandName_to_attack_air','to_attack_air'):'Anfall luftmål',
('CommandName_to_attack_land','to_attack_land'):'Anfall markmål',
('CommandName_cudgel_lady','cudgel_lady'):'Kvinna med träklubba',
('CommandName_magic_attack','magic_attack'):'Anfall med magi',
('CommandName_fire_arrow','fire_arrow'):'Skjut en eldpil',
('CommandName_golden_arrow','golden_arrow'):'Skjut en guldpil',
('CommandName_arrow_of_death','arrow_of_death'):'Skjut en dödspil',
}
result={};missing=[]
for r in base:
 k,s=r['key'],r['source_forms'].get('other');v=overrides.get((k,s),T.get(norm(s)))
 if not v:missing.append((k,s,norm(s)))
 else:result[k+'\t'+s]=v
if missing:print('MISSING',json.dumps(missing,ensure_ascii=False,indent=2));raise SystemExit(2)
if len(result)!=len(base):raise SystemExit(f'count mismatch {len(result)} != {len(base)}')
(D/'proposal-megapack-c11.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'base_rows':len(base),'proposals':len(result),'unique_targets':len(set(result.values()))},ensure_ascii=False))
