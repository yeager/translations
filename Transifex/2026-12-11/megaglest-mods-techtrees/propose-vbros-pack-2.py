import json
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text());base=[r for r in rows if r['resource']=='vbros_pack_2' and not r['translated']]
T={
'vbros pack 2':'VBros-paket 2','gauls':'Gallerna','bard song':'bardsång','mechanics':'mekanik','points':'poäng','potion of agility':'smidighetsdryck','potion of health':'hälsodryck','potion of poison':'giftdryck','potion of strength':'styrkedryck','powder':'krut','stone bricks':'stenblock','upgrade powder':'Uppgradera krutet','axeman':'yxkämpe','produce smithy':'Bygg en smedja','upgrade blades':'Uppgradera klingorna','upgrade points':'Uppgradera poängen','boar':'vildsvin','cacofonix the bard':'Troubadix, barden','copter':'helikopter','robotic':'robotisk','get off copter':'Kliv ur helikoptern','crossbow man':'armborstskytt','mount horse':'Sitt upp på hästen','dog':'hund','dog trainer':'hundtränare','train dog':'Träna hunden','produce boar':'Skapa vildsvin','produce mounted swordsman':'Skapa beriden svärdskämpe','produce mounted crossbow man':'Skapa beriden armborstskytt','helvetii warrior':'helvetisk krigare','hermit':'eremit','build potion stand':'Bygg ett dryckesstånd','mounted crossbow man':'beriden armborstskytt','mounted swordsman':'beriden svärdskämpe','potion stand':'dryckesstånd','boil potion of agility':'Brygg en smidighetsdryck','boil potion of health':'Brygg en hälsodryck','boil potion of poison':'Brygg en giftdryck','boil potion of strength':'Brygg en styrkedryck','serf':'livegen','build defence':'Bygg försvarsverk','build copter':'Bygg en helikopter','serf hut':'livegenstuga','produce serf':'Skapa livegen','smithy':'smedja','statue':'staty','tree house':'träkoja','produce dog trainer':'Skapa hundtränare','produce helvetii warrior':'Skapa helvetisk krigare','produce hermit':'Skapa eremit','produce cacofonix the bard':'Skapa Troubadix, barden','upgrade bard song':'Uppgradera bardsången','vercingetorix':'Vercingetorix','assassinate':'Lönnmörda','vercingetorixs hut':"Vercingetorix' koja",'produce vercingetorix':'Skapa Vercingetorix','upgrade mechanics':'Uppgradera mekaniken','upgrade stone bricks':'Uppgradera stenblocken','warrior hut':'krigarkoja','produce crossbow man':'Skapa armborstskytt','produce axeman':'Skapa yxkämpe','greece':'Grekland','advanced buildings':'avancerade byggnader','advanced training':'avancerad träning','barley bales':'kornbalar','golden arrow':'guldpil','helmets':'hjälmar','pandora':'Pandora','advanced barracks':'avancerad kasern','produce hoplite':'Skapa hoplit','produce psiloi':'Skapa slungkastare','produce peltast':'Skapa peltast','produce calvary':'Skapa kavalleri','build onager':'Bygg en onager','create advanced training field':'Bygg ett fält för avancerad träning','air box':'luftlåda','alexander':'Alexander','attack sword':'Anfall med svärd','artemis':'Artemis','arrow of death':'dödspil','atlas':'Atlas','hercules':'Herkules','barley field':'kornfält','research barley bales':'Forska i kornbalar','advance barracks':'Uppgradera kasernen','upgrade helmets':'Uppgradera hjälmarna','calvary':'kavalleri','build oxybeles':'Bygg en oxybeles','research advanced buildings':'Forska i avancerade byggnader','hoplite':'hoplit','onager':'onager','oxybeles':'oxybeles','build chariot':'Bygg en stridsvagn','produce alexander':'Skapa Alexander','produce artemis':'Skapa Artemis','peltast':'peltast','psiloi':'slungkastare','produce dragon':'Skapa drake','produce atlas':'Skapa Atlas','research pandora':'Forska i Pandora','research golden arrow':'Forska i guldpilen','tower':'torn','trojan horse':'trojansk häst','escape on':'Aktivera flykt','escape off':'Inaktivera flykt'}
overrides={
('UnitTypeName_cacofonix_the_bard','cacofonix the bard'):'Troubadix, barden',
('CommandName_train_dog','train dog'):'Träna hunden',
('CommandName_produce_smithy','produce smithy'):'Bygg en smedja',
('CommandName_create_advanced_training_field','create advanced training field'):'Bygg ett fält för avancerad träning',
('UnitTypeName_vercingetorixs_hut','vercingetorixs hut'):"Vercingetorix' koja",
('UnitTypeName_calvary','calvary'):'kavalleri',
('CommandName_produce_calvary','produce calvary'):'Skapa kavalleri',
('CommandName_escape_on','escape on'):'Aktivera flykt',
('CommandName_escape_off','escape off'):'Inaktivera flykt'
}
result={};missing=[]
for r in base:
 k,s=r['key'],r['source_forms'].get('other');v=overrides.get((k,s),T.get(s))
 if not v:missing.append((k,s))
 else:result[k+'\t'+s]=v
if missing:print('MISSING',json.dumps(missing,ensure_ascii=False,indent=2));raise SystemExit(2)
if len(result)!=len(base):raise SystemExit(f'count mismatch {len(result)} != {len(base)}')
(D/'proposal-vbros-pack-2.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'base_rows':len(base),'proposals':len(result),'unique_targets':len(set(result.values()))},ensure_ascii=False))
