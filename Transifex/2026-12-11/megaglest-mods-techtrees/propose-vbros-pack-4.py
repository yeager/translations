import json
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text())
base=[r for r in rows if r['resource']=='vbros_pack_4' and not r['translated']]
T={
'vbros pack 4':'VBros-paket 4','drm':'DRM','net':'nät','virus':'virus','cd':'CD','detirium':'Detirium','memory':'minne','patriotism':'patriotism','PC':'PC',
'agp slot':'AGP-fack','encryption':'kryptering','over clocking':'överklockning','pci slot':'PCI-fack','quad core':'fyrkärnig processor','speed':'hastighet','voltage':'spänning',
'bit':'bit','build more':'Bygg fler','circuit':'krets','computer fan':'datorfläkt','produce fan':'Skapa fläkt','research speed':'Forska i hastighet','cpu':'CPU','produce bit':'Skapa bit',
'upgrade to quad core':'Uppgradera till fyrkärnig processor','drm off':'Stäng av DRM','drm on':'Aktivera DRM','drm detector':'DRM-detektor','fan':'fläkt','stand ground':'Håll stånd',
'fibre optic':'fiberoptisk kabel','optical':'optisk','compresed':'komprimerad','graphics card':'grafikkort','research over clocking':'Forska i överklockning',
'upgrade agp slot':'Uppgradera AGP-facket','upgrade pci slot':'Uppgradera PCI-facket','hacked connection':'hackad anslutning','hard drive':'hårddisk','produce circuit':'Skapa krets',
'produce fibre optic':'Skapa fiberoptisk kabel','ram':'RAM','produce led':'Skapa LED','led':'LED','memory stick':'minnesmodul','network card':'nätverkskort','produce virus':'Skapa virus',
'enable a hacked connection':'Aktivera en hackad anslutning','research encryption':'Forska i kryptering','research drm':'Forska i DRM','power supply':'nätaggregat',
'upgrade voltage':'Höj spänningen','sound card':'ljudkort','usb drive':'USB-enhet','un-removable':'omöjlig att ta bort',
'boiled eggs':'kokta ägg','low gravity':'låg gravitation','spray strength':'spraystyrka','atomic launcher':'atomraketkastare','boiler':'ångpanna','produce martegger':'Skapa Martegger',
'research boiled eggs':'Forska i kokta ägg','capsule':'kapsel','call a martian out':'Kalla fram en marsian','capsule lanucher':'kapselavfyrningsramp',
'research spray strength':'Forska i spraystyrka','energy tank':'energitank','fallen capsule':'nedfallen kapsel','flotopus':'Flotopus','high frequency tower':'högfrekvenstorn',
'research low gravity':'Forska i låg gravitation','produce slimemarten':'Skapa slemmarsian','long neck':'långhals','sharp teeth':'vassa tänder','martain':'marsian',
'build destroyers':'Bygg jagare','evolve in to maritch':'Utvecklas till Maritch','martegger':'Martegger','minstrel':'trubadur','lay shellmar':'Lägg ett Shellmar-ägg',
'lay toothmart':'Lägg ett Toothmart-ägg','lay flotopus':'Lägg ett Flotopus-ägg','go in war machine':'Gå in i krigsmaskinen','ray maritch':'Ray Maritch',
'lebar':'Lebar','kelmer':'Kelmer','ray tower':'stråltorn','shellmar':'Shellmar','slimemarten':'slemmarsian','slipery':'hal','gooy':'geggig','slimy':'slemmig',
'ice arow':'ispil','fire arow':'eldpil','toothmart':'Toothmart','sharp':'vass','war machine':'krigsmaskin','ray':'stråle','lazer':'laser','lazer gun air':'Luftburen laserkanon',
'moon':'Månen','fusion power':'fusionskraft','intelligent life':'intelligent liv','interplanetary communications':'interplanetär kommunikation',
'planet connections':'planetförbindelser','star mapping':'stjärnkartläggning','univerasl understanding':'universell förståelse','anti aircraft gun':'luftvärnskanon',
'astronaut':'astronaut','build telescope':'Bygg ett teleskop','build particle cannon':'Bygg en partikelkanon','build excavator':'Bygg en grävmaskin',
'astrophysicist':'astrofysiker','search for gold':'Leta efter guld','base':'bas','produce astronaut':'Skapa astronaut','buggy':'terrängbil','detirium tank':'Detiriumtank',
'produce detirium':'Skapa Detirium','energy soldier':'energisoldat','excavator':'grävmaskin','garage':'garage','produce buggy':'Skapa terrängbil',
'produce grav tank':'Skapa gravstridsvagn','grav tank':'gravstridsvagn','holding base':'försvarsbas','produce energy soldier':'Skapa energisoldat',
'produce plasma gunner':'Skapa plasmaskytt','produce phaser':'Skapa faservapen','homing missile launcher':'målsökande missilavfyrningsramp',
'launching pad':'uppskjutningsramp','produce shuttle pod':'Skapa skyttelkapsel','produce satellite':'Skapa satellit','upgrade fusion power':'Uppgradera fusionskraften',
'particle cannon':'partikelkanon','phaser':'faservapen','plasma gunner':'plasmaskytt','research centre':'forskningscentrum','produce astrophysicist':'Skapa astrofysiker',
'connect planets':'Anslut planeterna','satellite':'satellit','upgrade interplanetary communications':'Uppgradera den interplanetära kommunikationen',
'shuttle pod':'skyttelkapsel','telescope':'teleskop','upgrade intelligent life':'Uppgradera intelligent liv','upgrade star mapping':'Uppgradera stjärnkartläggningen',
'upgrade univerasl understanding':'Uppgradera den universella förståelsen','usa':'USA','bullets':'kulor','free vote':'fri rösträtt','freedom':'frihet','jet fuel':'flygbränsle',
'missiles':'missiler','nuclear compression':'kärnkompression','patriots':'patrioter','bank':'bank','produce citizen':'Skapa medborgare','black guy':'svart man',
'defence':'Försvara','bomber':'bombflygplan','citizen':'medborgare','promote to gunner':'Befordra till skytt','combat knifer':'knivsoldat',
'fighter jet':'stridsflygplan','power':'kraft','promote to bomber':'Befordra till bombflygare','flag':'flagga','high':'hög','gunner':'skytt',
'promote machine gun man':'Befordra till kulspruteskytt','liberty bell':'Frihetsklockan','find patriots':'Hitta patrioter',
'fight for the right to vote':'Kämpa för rätten att rösta','machine gun man':'kulspruteskytt','missile launcher':'missilavfyrningsramp',
'nurse':'sjuksköterska','promote to sniper':'Befordra till prickskytt','pentagon':'Pentagon','research nuclear compression':'Forska i kärnkompression',
'research bullets':'Forska i kulor','research jet fuel':'Forska i flygbränsle','president':'president','snipe':'Prickskjut',
'recruit machine gunner':'Rekrytera kulspruteskytt','statue of liberty':'Frihetsgudinnan','make a free black':'Gör en svart man fri',
'make a free woman':'Gör en kvinna fri','tank':'stridsvagn','uncle sam':'Onkel Sam','usa attack':'USA-anfall',
'recruit combat knifer':'Rekrytera knivsoldat','recruit fighter jet':'Rekrytera stridsflygare','recruit tank':'Rekrytera stridsvagn',
'recruit sniper':'Rekrytera prickskytt','white house':'Vita huset','produce uncle sam':'Skapa Onkel Sam','produce president':'Skapa president',
'open up freedom':'Öppna vägen till frihet'
}
# Disambiguate repeated short source strings by Transifex key.
overrides={
('ArmorTypeName_drm','drm'):'DRM',('UpgradeTypeName_drm','drm'):'DRM',('UnitTypeName_drm','drm'):'DRM',
('ResourceTypeName_memory','memory'):'minne',('UpgradeTypeName_speed','speed'):'hastighet',('CommandName_research_speed','research speed'):'Forska i hastighet',
('AttackTypeName_cd','cd'):'CD',('UnitTypeName_cpu','cpu'):'CPU',('UnitTypeName_ram','ram'):'RAM',
('UnitTypeName_detirium','detirium'):'Detirium',('ResourceTypeName_detirium','detirium'):'Detirium',
('UpgradeTypeName_missiles','missiles'):'missiler',('CommandName_missiles','missiles'):'Avfyra missiler',
('LevelName_power','power'):'kraft',('FactionName_usa','usa'):'USA',('FactionName_PC','PC'):'PC',
('CommandName_research_over_clocking','research over clocking'):'Forska i överklockning',
('UnitTypeName_memory_stick','memory stick'):'minnesmodul',('UnitTypeName_bomber','bomber'):'bombflygplan',
('CommandName_defence','defence'):'Försvara',('UnitTypeName_fibre_optic','fibre optic'):'fiberoptisk kabel',
('UpgradeTypeName_quad_core','quad core'):'fyrkärnig processor',('UpgradeTypeName_agp_slot','agp slot'):'AGP-fack',
('UpgradeTypeName_pci_slot','pci slot'):'PCI-fack',('CommandName_produce_led','produce led'):'Skapa LED',
('CommandName_produce_ram','produce ram'):'Skapa RAM',('UnitTypeName_power_supply','power supply'):'nätaggregat',
('ResourceTypeName_patriotism','patriotism'):'patriotism',('CommandName_make_a_free_black','make a free black'):'Gör en svart man fri',
('CommandName_make_a_free_woman','make a free woman'):'Gör en kvinna fri'
}
missing=[];result={}
for r in base:
 k,s=r['key'],r['source_forms'].get('other')
 v=overrides.get((k,s),T.get(s))
 if not v:missing.append((k,s))
 else:result[k+'\t'+s]=v
if missing:print('MISSING',json.dumps(missing,ensure_ascii=False,indent=2));raise SystemExit(2)
if len(result)!=len(base):raise SystemExit(f'count mismatch {len(result)}!={len(base)}')
(D/'proposal-vbros-pack-4.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'base_rows':len(base),'proposals':len(result),'unique_targets':len(set(result.values()))},ensure_ascii=False))
