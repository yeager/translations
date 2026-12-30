from pathlib import Path
import polib,re,json,csv
r=Path(__file__).parent
src=polib.pofile(str(r/'base.en.po'))
out=polib.POFile()
out.metadata=dict(src.metadata,Language='sv',**{'Language-Team':'Swedish','Last-Translator':'Swedish localization draft','X-Generator':'Local review draft'})
types={'cosmic':'Kosmisk','earth':'Jord','fire':'Eld','frost':'Frost','heroic':'Heroisk','metal':'Metall','lightning':'Blixt','normal':'Normal','shadow':'Skugga','sky':'Himmel','venom':'Gift','water':'Vatten','wood':'Trä'}
names={}
for k,t in types.items():
 names[k+'_berry']=t+'bär' if k not in ('cosmic','heroic','normal') else {'cosmic':'Kosmiskt bär','heroic':'Heroiskt bär','normal':'Normalt bär'}[k]
 names[k+'_berry_description']='Ändrar Tuxemonens typ till '+t.lower()+'.'
for k,n in {'potion':'Dryck','super_potion':'Superdryck','imperial_potion':'Kejsardryck','mega_potion':'Megadryck','ancient_tea':'Forntida te','imperial_tea':'Kejsarte','mystery_tea':'Mystiskt te','tea':'Te','revive':'Återupplivare','tuxeball':'Tuxeball'}.items():names[k]=n
for k in ('potion','super_potion','imperial_potion','mega_potion'):
 e=src.find(k+'_description');n=re.search(r'by (\d+) HP',e.msgstr).group(1)
 names[k+'_description']='Återställer '+n+' HP hos en Tuxemon.'
for k in ('ancient_tea','imperial_tea','mystery_tea','tea'):
 e=src.find(k+'_description');n=re.search(r'[\d,]+',e.msgstr).group().replace(',',' ')
 names[k+'_description']='Ger en Tuxemon '+n+' XP.'
names.update({
'revive_description':'Återupplivar en utslagen Tuxemon och återställer hälften av dess HP.',
'tuxeball_description':'Fångar en Tuxemon.',
})
for k,t in {'earth':'jord','fire':'eld','metal':'metall','water':'vatten','wood':'trä'}.items():
 names['tuxeball_'+k]=t.capitalize()+'-Tuxeball'
 names['tuxeball_'+k+'_description']='Fångar Tuxemon av typen '+t+' lättare.'
for k,n,desc in [
 ('male','Hane-Tuxeball','Fångar Tuxemon av hankön lättare.'),
 ('female','Hona-Tuxeball','Fångar Tuxemon av honkön lättare.'),
 ('neuter','Könsneutral Tuxeball','Fångar könsneutrala Tuxemon lättare.'),
 ('park','Park-Tuxeball','Parkens officiella fångstredskap. Det fungerar bara inne i parken.'),
 ('candy','Godis-Tuxeball','Fångar en Tuxemon och höjer dess nivå med ett vid fångsten.'),
 ('lavish','Lyx-Tuxeball','Har betydligt högre fångstchans än ädel-Tuxeball.'),
 ('ancient','Forntida Tuxeball','En Tuxeball från förr som kan fånga vilken Tuxemon som helst utan att misslyckas.'),
 ('crusher','Krossar-Tuxeball','Den här Tuxeballen bryter igenom försvaret och får högre fångstchans ju högre motståndarens försvar är. Den misslyckas om ett skyddande tillstånd är aktivt.'),
 ('xero','Xero-Tuxeball','Den här ovanliga Tuxeballen ökar fångstchansen om motståndarens Tuxemon har en annan typ än din, men minskar den om typerna är desamma.'),
 ('omni','Omni-Tuxeball','Den här ovanliga Tuxeballen ökar fångstchansen om motståndarens Tuxemon har samma typ som din, men minskar den om typerna skiljer sig åt.'),
 ('hardened','Härdad Tuxeball','Fångar en Tuxemon och går inte sönder om fångsten misslyckas.'),
 ('hearty','Mustig Tuxeball','Vid fångst ändras Tuxemonens positiva smak till mustig.'),
 ('peppy','Sprallig Tuxeball','Vid fångst ändras Tuxemonens positiva smak till sprallig.'),
 ('refined','Förfinad Tuxeball','Vid fångst ändras Tuxemonens positiva smak till förfinad.'),
 ('salty','Salt Tuxeball','Vid fångst ändras Tuxemonens positiva smak till salt.'),
 ('zesty','Kryddig Tuxeball','Vid fångst ändras Tuxemonens positiva smak till kryddig.'),
 ('grand','Storartad Tuxeball','Ger ännu högre fångstchans än lyx-Tuxeball.'),
 ('majestic','Majestätisk Tuxeball','Det främsta valet för att fånga även de mest svårfångade Tuxemon.'),
 ('noble','Ädel Tuxeball','En måttlig förbättring av den vanliga Tuxeballen.'),
 ('diurnal','Dag-Tuxeball','Fångar lättare på dagen men är betydligt mindre effektiv på natten.'),
 ('nocturnal','Natt-Tuxeball','Fångar lättare på natten men är betydligt mindre effektiv på dagen.'),
 ('gambler','Spelarens Tuxeball','Den här Tuxeballens fångstchans varierar kraftigt, från mycket låg till exceptionellt hög.'),
 ]:
 names['tuxeball_'+k]=n;names['tuxeball_'+k+'_description']=desc
for k,n in {'armour':'rustning','dodge':'undvikande','melee':'närkamp','ranged':'avståndsförmåga','speed':'hastighet'}.items():
 names['boost_'+k]='Stärk '+n
 names['boost_'+k+'_description']='Höjer värdet för '+n+' med två steg under resten av striden.'
for k,n,gem in [('armour','rustning','diamanten'),('dodge','undvikande','opalen'),('hp','HP','kvartsen'),('melee','närkamp','rubinen'),('ranged','avståndsförmåga','smaragden'),('speed','hastighet','spinellen')]:
 names['raise_'+k]='Höj '+n
 names['raise_'+k+'_description']='Lär av '+gem+' och träna upp '+n+'.'
pairs=[
('alpha_seep','Alfadoftsekret','Tjockt slemhaltigt sekret från doftkörtlarna hos rovdjur högst upp i näringskedjan, insamlat när deras revircykel når sin höjdpunkt.'),
('repellent','Avskräckningssprej','Håll vilda möten borta med den här illaluktande sprejen.'),
('fishing_rod','Fiskespö','Fånga fisk.'),
('poseidon','Poseidon','Fiskespö för proffs.'),
('neptune','Neptunus','Avancerat fiskespö.'),
('hatchet','Yxa','Röj undan besvärliga stockar med yxan.'),
('surfboard','Surfbräda','Från din mamma. Den låter dig färdas snabbare.'),
('gold_pass','Guldkort','Njut av katedralens lyxtjänster.'),
('dojo_pass','Dojo-kort','Ger en person tillträde till elementens dojo.'),
('book_wishes','Önskeboken','Prestationsmaniakens lista över prestationer du kan försöka uppnå.'),
('earthmover_key','Jordflyttarnyckel','Kan vara till nytta om en gigantisk jordflyttare blockerar vägen.'),
('sledgehammer','Slägga','Slå sönder grå stenblock.'),
('shammer_fossil','Shammer-fossil','Det liknar skallen från en forntida hund, men är hårt som sten.'),
('rhincus_fossil','Rhincus-fossil','Det liknar skallen från en tandförsedd fågel, men är hårt som sten.'),
('nu_phone','Nu-telefon','Med den kan du göra mycket, till exempel ringa hem.'),
('bivouac','Bivack','Vila som på ett riktigt läkecenter. Förbrukas när den används.'),
('drone','Drönare','Byt ut en Tuxemon i laget mot en från förvaringen.'),
('spyder_pass','Spyder-pass','Det här borde ge dig tillträde till platser som bara Spyders konspiratörer får besöka.'),
('app_radio','Radioapp','Lyssna på lokala sändningar, uppdragsnyheter och bakgrundsprat från hela regionen.'),
('app_banking','Bankapp','Kom åt dina pengar när du är i en stad.'),
('app_contacts','Kontaktapp','Ring dina vänner och utmana valfria personer på strid.'),
('app_map','Kartapp','Använd den här på telefonen för att se var du är.'),
('app_renaming','Namnapp','Ge din Tuxemon en ny identitet med ett nytt namn. Gör den till din egen!'),
('app_tuxepedia','Tuxepedia-app','Håll reda på information om Tuxemon här och dela den med världen.'),
]
for k,n,d in pairs:names[k]=n;names[k+'_description']=d
import csv
with (r/'next-items.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  k,n,d=row;names[k]=n;names[k+'_description']=d
with (r/'more-items.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  k,n,d=row;names[k]=n;names[k+'_description']=d
moves={'all_in':'Allt in','solar_synthesis':'Solsyntes','blade':'Klinga','panjandrum':'Panjandrum','scope':'Sikte','shadow_boxing':'Skuggboxning','avalanche':'Lavinsnö','acid':'Syra','frostbite':'Frostbett','ubuntu':'Ubuntu','leaf_barrage':'Lövskur','ice_shield':'Issköld','supernova':'Supernova','vorpal':'Vorpal','blossom':'Blomning','surf':'Surf','altitude':'Höjd'}
moves.update({'solar_synthesis':'Syntes av solljus','shadow_boxing':'Skuggboxning','avalanche':'Lavinsnö'})
for k,n in moves.items():
 names['tm_'+k]='Teknikhandbok: '+n
 if k!='all_in':names['tm_'+k+'_description']='En teknikhandbok som lär ut tekniken '+n+'.'
# The source reuses tm_all_in_description for two different techniques.
for k,n in {'earth':'jord','fire':'eld','metal':'metall','water':'vatten','wood':'trä'}.items():
 names['tm_'+k]='Teknikhandbok ('+n+')'
 names['tm_'+k+'_description']='Lär ut den aktuella tekniken av typen '+n+'.'
 names['mm_'+k]='Teknikmodul ('+n+')'
 names['mm_'+k+'_description']='Lär ut den aktuella tekniken av typen '+n+'. Sedan förbrukas modulen.'
with (r/'third-items.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  k,n,d=row;names[k]=n;names[k+'_description']=d
names['xp_feeder_description']=names['xp_feeder_description'].replace(' Resten','\n Resten')
for k,t in types.items():
 names[k+'_mantle']=t+'mantel' if k not in ('cosmic','heroic','normal') else {'cosmic':'Kosmisk mantel','heroic':'Heroisk mantel','normal':'Normal mantel'}[k]
 names[k+'_mantle_description']='Ger motståndskraft mot typen '+t.lower()+'.'
with (r/'interface.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;names[src[int(i)].msgid]=v.replace('\\n','\n')
with (r/'status.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;names[src[int(i)].msgid]=v.replace('\\n','\n')
with (r/'techniques.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,n,d=row;i=int(i)
  names[src[i].msgid]=d;names[src[i+1].msgid]=n
with (r/'techniques-extra.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;names[src[int(i)].msgid]=v
with (r/'techniques-next.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,n,d=row;i=int(i);names[src[i].msgid]=d;names[src[i+1].msgid]=n
skip={'tm_all_in_description','ox_stick','ox_stick_description','blade','blade_description','bomb','bomb_description','bullet','bullet_description','depth_charge','depth_charge_description','depth_charge_success','depth_charge_fail','flamethrower','flamethrower_description','harpoon','harpoon_description','hook','hook_description','icicle_spear','icicle_spear_description','horn','horn_description','implosion','implosion_description'}
with (r/'techniques-more.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,n,d=row;i=int(i);names[src[i].msgid]=d;names[src[i+1].msgid]=n
with (r/'techniques-more-extra.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;names[src[int(i)].msgid]=v
skip.update({'leaf_stab','leaf_stab_description','needle','needle_description','perfect_cut','perfect_cut_description','one_two','one_two_description','rust_bomb','rust_bomb_description','saber','saber_description'})
for k in skip:names.pop(k,None)
with (r/'techniques-last.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,n,d=row;i=int(i);names[src[i].msgid]=d;names[src[i+1].msgid]=n
with (r/'techniques-last-extra.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;names[src[int(i)].msgid]=v
names['solar_synthesis']='Solsyntes'
names['solar_synthesis_fail']='Bristen på solljus hindrar läkningen.'
skip.update({'tip','tip_description','torch','torch_description','strangulation','strangulation_description','shrapnel','shrapnel_description','shuriken','shuriken_description','sleep_bomb','sleep_bomb_description','slice','slice_description','needle','needle_description','staff_smash','staff_smash_description','tonguespear','tonguespear_description','viper','viper_description'})
for k in skip:names.pop(k,None)
with (r/'world.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  if len(row)==3:
   i,n,d=row;i=int(i);names[src[i].msgid]=d;names[src[i+1].msgid]=n;continue
  i,v=row;i=int(i)
  if v=='@SOURCE@':v=src[i].msgstr
  names[src[i].msgid]=v.replace('@D@',chr(36)).replace('\\n','\n')
for i in list(range(1298,1304))+list(range(1304,1309)):
 n=src[i].msgstr.split()[-1];names[src[i].msgid]='Väg '+n
for i in (1312,1313,1314,1317,1318):
 n=src[i].msgstr.split()[-1]
 names[src[i].msgid]='Taba stridsarena – '+('stridsrum ' if i<=1314 else 'gång ')+n
for i in (1296,1311,1356,1357,1397):
 names[src[i].msgid]={1296:'Väg 1',1311:'Taba',1356:src[i].msgstr,1357:'Slumpmässig',1397:src[i].msgstr}[i]
skip.update({'shuriken','water_bullet','water_bullet_description','crystal_town','crystal_town_description'})
with (r/'menus-next.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('\\n','\n')
skip.update(src[i].msgid for i in (1603,1604,1655,1656))
with (r/'bestiary-next.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v+(' ' if src[i].msgstr.endswith(' ') else '')
for i in range(1556,1680,2):
 if i not in (1604,1656): names[src[i].msgid]=src[i].msgstr
skip.update(src[i].msgid for i in (1733,1734))
with (r/'bestiary-more.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v+(' ' if src[i].msgstr.endswith(' ') else '')
for i in range(1680,1770,2):
 if i != 1734: names[src[i].msgid]=src[i].msgstr
with (r/'bestiary-third.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v+(' ' if src[i].msgstr.endswith(' ') else '')
for i in range(1770,1870,2): names[src[i].msgid]=src[i].msgstr
skip.update(src[i].msgid for i in (1939,1940))
with (r/'bestiary-fourth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v+(' ' if src[i].msgstr.endswith(' ') else '')
for i in range(1870,1970,2):
 if i != 1940: names[src[i].msgid]=src[i].msgstr
skip.update(src[i].msgid for i in (1983,1984,2021,2022))
with (r/'bestiary-fifth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v+(' ' if src[i].msgstr.endswith(' ') else '')
for i in range(1970,2070,2):
 if i not in (1984,2022): names[src[i].msgid]=src[i].msgstr
skip.update(src[i].msgid for i in (2089,2090,2107,2108))
with (r/'bestiary-sixth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v+(' ' if src[i].msgstr.endswith(' ') else '')
for i in range(2070,2170,2):
 if i not in (2090,2108): names[src[i].msgid]=src[i].msgstr
skip.update(src[i].msgid for i in (2089,2090,2107,2108))
with (r/'bestiary-seventh.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i)
  names[src[i].msgid]=v+(' ' if src[i].msgstr.endswith(' ') else '')
for i in range(2170,2270,2):
 if i != 2224: names[src[i].msgid]=src[i].msgstr
names[src[2223].msgid]=src[2223].msgstr
skip.update(src[i].msgid for i in (2305,2306))
with (r/'bestiary-eighth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v+(' ' if src[i].msgstr.endswith(' ') else '')
for i in range(2270,2370):
 if i != 2306 and not src[i].msgid.endswith('_description') and src[i].msgid not in names:
  names[src[i].msgid]=src[i].msgstr
with (r/'categories.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v
skip.update(src[i].msgid for i in (2505,2506))
with (r/'categories-next.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v
skip.add(src[2591].msgid)
with (r/'categories-third.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v
with (r/'world-labels.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v
with (r/'calendar-npc.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v
with (r/'dialogue-next.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('\\n','\n')
with (r/'dialogue-more.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'dialogue-third.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'dialogue-fourth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.add(src[3276].msgid)
with (r/'dialogue-fifth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i)
  if i != 3276: names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'dialogue-sixth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'dialogue-seventh.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.update(src[i].msgid for i in (3660,3661))
with (r/'dialogue-eighth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.update(src[i].msgid for i in (3692,3693))
with (r/'dialogue-ninth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.update(src[i].msgid for i in (3835,3836,3847,3848,3849,3851,3865))
with (r/'dialogue-tenth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.update(src[i].msgid for i in (3872,3873,3874,3875,3890,3894,3895,3964,3967,3968,3969))
with (r/'dialogue-eleventh.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.add(src[4011].msgid)
with (r/'dialogue-twelfth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.update(src[i].msgid for i in (4079,4109,4110,4111,4113,4162,4163,4164,4165,4166,4167,4168,4169,4170,4171))
with (r/'dialogue-thirteenth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.add(src[4238].msgid)
with (r/'dialogue-fourteenth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.update(src[i].msgid for i in (4316,4317,4319,4322,4323,4328,4329,4333))
with (r/'dialogue-fifteenth.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'npc-names.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v
with (r/'npc-names-next.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'scene-next.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.update(src[i].msgid for i in (4682,4683,4684,4685))
with (r/'scene-following.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.add(src[4784].msgid)
with (r/'dojo-following.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
skip.add(src[4899].msgid)
with (r/'greenwash-following.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'eclipse-scenes.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'lion-scenes.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'cathedral-scenes.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'park-scenes.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'classic-scenes.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'water-scenes.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'glitch-scenes.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
with (r/'recovered-safe.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);skip.discard(src[i].msgid);names[src[i].msgid]=v.replace('@D@',chr(36)).replace('@N@',chr(10))
# gettext requires the key and value to agree on a final newline.
names['spyder_timber_dante2']=names['spyder_timber_dante2'].rstrip()
with (r/'recovered-techniques.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);skip.discard(src[i].msgid);names[src[i].msgid]=v
with (r/'recovered-dialogue.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);skip.discard(src[i].msgid);names[src[i].msgid]=v.replace('@N@',chr(10))
with (r/'dialogue-context-review.tsv').open() as f:
 for row in csv.reader(f,delimiter='\t'):
  i,v=row;i=int(i);skip.discard(src[i].msgid);names[src[i].msgid]=v.replace('@N@',chr(10))
with (r/'semantic-review.tsv').open() as f:
 for key,value in csv.reader(f,delimiter='\t'):
  assert key in names,key
  names[key]=value
with (r/'context-followup.tsv').open() as f:
 for i,v in csv.reader(f,delimiter='\t'):
  i=int(i);skip.discard(src[i].msgid);names[src[i].msgid]=v.replace('@N@',chr(10))
with (r/'radio-followup.tsv').open() as f:
 for i,v in csv.reader(f,delimiter='\t'):
  i=int(i);skip.discard(src[i].msgid);names[src[i].msgid]=v.replace('@N@',chr(10))
with (r/'correspondence-followup.tsv').open() as f:
 for i,v in csv.reader(f,delimiter='\t'):
  i=int(i);skip.discard(src[i].msgid);names[src[i].msgid]=v.replace('@N@',chr(10))
selected=[e for e in src[:5403] if e.msgid not in skip]
assert set(e.msgid for e in selected)==set(names),(set(e.msgid for e in selected)-set(names),set(names)-set(e.msgid for e in selected))
seen=set()
for e in src:
 if e.msgid in seen:continue
 seen.add(e.msgid)
 n=polib.POEntry(msgid=e.msgid,msgstr=names.get(e.msgid,''),comment='English: '+e.msgstr,occurrences=e.occurrences)
 out.append(n)
out.save(str(r/'base.sv.po'))
with (r/'review.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['key','english','swedish'])
 for e in selected:w.writerow([e.msgid,e.msgstr,names[e.msgid]])
q=polib.POFile();q.metadata=out.metadata
for e in out:
 if not e.msgstr:continue
 q.append(polib.POEntry(msgid=src.find(e.msgid).msgstr.rstrip() if e.msgid=='spyder_timber_dante2' else src.find(e.msgid).msgstr,msgstr=e.msgstr,msgctxt=e.msgid))
q.save(str(r/'qa.po'));(r/'text.txt').write_text('\n'.join(e.msgstr for e in out if e.msgstr))
print('translated',len(names),'total',len(out))
