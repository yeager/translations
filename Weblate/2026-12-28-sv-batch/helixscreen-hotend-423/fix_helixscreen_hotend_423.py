import json,polib,yaml,re,collections
from pathlib import Path
base=json.load(open('helixscreen-local-merged-412.json'))
src=yaml.safe_load(Path('helixscreen-sv-current-draft.yml').read_text())['translations']
p=polib.pofile('helixscreen-current-proposals.po')
assert {e.msgid for e in p}==set(src)
base={e.msgid:base.get(e.msgctxt,src[e.msgid]) for e in p}
translations={
"Filament can't be loaded below the minimum extrude temperature. Set a hotend target (e.g. 220°C for PLA, 240°C for PETG), wait for it to reach temperature, then try again":'Filamentet kan inte matas in under lägsta extruderingstemperatur. Ställ in måltemperaturen för din hotend (t.ex. 220 °C för PLA, 240 °C för PETG), vänta tills den når temperaturen och försök sedan igen',
'Follow your manual to swap the nozzle or hotend.':'Följ handboken för att byta munstycke eller hotend.',
'Heat the hotend.':'Värm din hotend.',
'Hotend':'Hotend',
'Hotend Fan':'Hotendfläkt',
'Hotend Heater':'Hotendvärmare',
"Lower the temperature in the slicer's filament profile, or raise max_temp only if the hotend is rated for it.":'Sänk temperaturen i skivarens filamentprofil eller höj max_temp endast om din hotend är klassad för det.',
'No hotend':'Ingen hotend',
'Part, hotend, and auxiliary fan speeds':'Varvtal för detalj-, hotend- och extrafläktar',
'Power off, seat the toolhead again and check its connector. If it happens again, the hotend sensor needs replacing.':'Stäng av strömmen, sätt tillbaka verktygshuvudet och kontrollera dess kontakt. Om det händer igen behöver sensorn i din hotend bytas.',
'Replace a worn nozzle or hotend':'Byt ut ett slitet munstycke eller en sliten hotend',
'Restart, seat the toolhead again and check that the hotend is fully inserted.':'Starta om, sätt tillbaka verktygshuvudet och kontrollera att din hotend sitter helt på plats.',
'Select the heaters Klipper uses for your bed and hotend':'Välj värmarna som Klipper använder för bädden och din hotend',
'The most this hotend melts, any material':'Det mesta som denna hotend smälter, oavsett material',
}
d=polib.POFile();d.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'};log=[]
for e in p:
 if e.msgid not in translations:continue
 t=translations[e.msgid]
 assert collections.Counter(re.findall(r'\{[^{}]*\}|%(?:\.\d+)?(?:zu|lu|[a-zA-Z])',e.msgid))==collections.Counter(re.findall(r'\{[^{}]*\}|%(?:\.\d+)?(?:zu|lu|[a-zA-Z])',t))
 log.append({'source':e.msgid,'before':base[e.msgid],'after':t})
 base[e.msgid]=t;d.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
assert len(d)==len(translations)==14
d.save('helixscreen-delta-423.po')
Path('helixscreen-sv-context-423.yml').write_text(yaml.safe_dump({'locale':'sv','translations':base},allow_unicode=True,sort_keys=False,width=1000000))
assert yaml.safe_load(Path('helixscreen-sv-context-423.yml').read_text())['translations']==base
json.dump(log,open('helixscreen-423-review.json','w'),ensure_ascii=False,indent=2)
print('Poster',len(base),'ändringar',len(d))
