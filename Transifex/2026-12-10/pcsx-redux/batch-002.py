import json,re,requests
from pathlib import Path
D=Path(__file__).parent;rows=json.loads((D/'live-rows.json').read_text())
T={
'46c347b70fdae1274b3b18beda0db7f4':'Visa PocketStation-skärmen',
'470b22ed870b9c15b7b94b05da7bdf5b':'Rensa bildrutan före ritning',
'471954f9e304c21867422b3f2e2e2286':'Signal',
'47d96b4e7158351a4c5156e2123b5629':'Handkontrollen ansluten: {}',
'47fdec576037237d950e9ada1e7d3d32':'GPU-typ',
'48063950223edd46cfff9368c04e714b':'Ingen profilerare har registrerats. Ett psyqo-program registrerar en genom att anropa psyqo::Profiler::install().',
'4a4fd8e65e2de4d5591d6a118a063581':'Loggar en MFC2, CFC2 eller SWC2 som läser ett GTE-register\nför snart efter att registret skrivits till. Konsolen ger då tillbaka det gamla värdet.\nPausas när felsökaren är aktiverad.\nKräver tolken.',
'4bf7cfea9d7e524f4bd13bf7502a70ca':'Räkna om EDC/ECC',
'4c62ebd04b93ae1cff94fff24775416b':'Docka',
'4ca53522582a8448bf5f25500220ae7d':'Rot',
'4cc1e64bced70d3bf8c936e455ce17e3':'Rensa ersättningar',
'4d89fe5ed734bd5964f2dd9a8b06f964':'Signatur',
'4d97b5411e764a4e989fc32d12256f77':'Välj mapp för skärmbilder',
'4e23d5d17d84d29f63635676e38338ad':'Det gick inte att stänga rapportfilen %s\n',
'4eccb7e8d63133191207430db50c279d':'LCD-läge: %08X (%s%s)',
'4f80406ada1e375c2ec2234f61c8f745':'Det här är ingen SoundFont-fil.',
'51f72c7161686b993a519bc647d58ee2':'Multitap-plats C ansluten till port 2',
'527e0a7fb7d399a39475964bcf676729':'ingen tonhöjd loggad',
'54270b2ff01f6d5e0d469b880deddac2':'Dela vänster/höger',
'547753d8a8c91daccfa96df479854df7':'Efter enveloppen',
'54800ce1f1adcf7d38d116b32762513e':'%llu instruktioner, %llu anrop',
'58b62599d9c0d1c4a6e1f13b887950b2':'Avkodat, före enveloppen',
'636a45ec2a6dc82e3674fb868b194638':'Det gick inte att läsa in minneskortet %s: oväntat filslut (%zu av %zu byte)\n',
'64342f716b351d116e645ea669bb7dda':'Skadade sektorer: %d',
'6583049bf516dea9ae9510b6fcc62be5':'Emulerar en konsol med 2 MB VRAM i stället för standardmässiga 1 MB\n, och exponerar det övre minnesbanken via\nGP1(09h). Funktionen finns i vissa modifierade konsoler och\nvissa arkadkort. En ändring av den här inställningen\nkräver omstart.',
'66cdfccd195930bb495bd1d48c1fa0bb':'Medelvärde',
'6903a107e01cc9222ca3b07c5f57366a':'Det finns inga fullständiga samplingar att exportera.',
'6a858980896cb9daee81930c61bc1696':'Funktion',
'6c2516d5a939bfa80aa25102dbd04159':'Mapp för skärmbilder',
'6c722c5729e761c6ce7622580c299867':'Vilken del av VRAM som utdatafönstret motsvarar för sonden och konturerna. Visningsområde är den buffert som visas. I spel med dubbelbuffring visas en buffert samtidigt som nästa bildruta ritas i den andra, så den loggade bildrutan är vanligtvis inte den som syns på skärmen. Ritområde placerar utdatafönstret över samma del av bufferten som bildrutan ritades i. Automatiskt väljer Ritområde om det inte överlappar bufferten som visas.',
'6e4d18d243e022069e79af056a353e4d':'Mapp för tillståndsfiler',
'7330c54cb5605e069d57e899d4ccb25c':'Tom lagring.',
'75c72082c65a3346d2c15ec23d5ea734':'Det här är ingen fil med maskinvaruhändelser.',
'7699917482ca9d77084c60b09928c3e3':'När alternativet är aktiverat anger du pixelns position för filtreringen genom att hålla pekaren över den och klicka i VRAM-visaren eller utdatafönstret.',
'777a40957a67fe5e1573147d4b24e8c2':'I 480i ritas varje rad. Om ritning till visningsområdet är avstängd hoppar konsolen över raderna i det fält som visas, vilket ger kamarteffekt i rörliga bilder. Tidsförloppet ändras inte.',
'798877f952bc97931da093ce3907dfbb':'Automatiskt fönster',
'79f4071f85d65a5772c7838c22265b08':'Gå till scratchpad-redigeraren',
'7d261bd35f9f5268cda283e9b2b7d4bc':'PocketStation: kärnavbildningen %s är %zu byte, men det förväntade värdet är 16384; enheten startades inte.\n',
'7d4d71a707dfc91529183537532ff6fc':'Det gick inte att skriva rapportfilen %s\n',
'80774fe27914082ec092ac0ef250a5da':'När alternativet är aktiverat visas bara kommandon som berör den angivna pixeln. Ange pixelns position i fälten nedan. Du kan ställa in pixelns position med knappen [Sond för VRAM] genom att hålla pekaren över pixeln och klicka i VRAM-visaren eller utdatafönstret.',
'808f9e069f2b988269fe109aec46044e':'BIOS för PocketStation',
'81ac234355bded069adaf5f9b2e146aa':'Det gick inte att skapa {}',
'8226c3e0f2bd978154244b2809692bff':'Välj mapp för tillståndsfiler',
'82603ee7521885f8e7d12e9f963ac36c':'Konturer i utdatafönstret:',
'82e16f65cc39dfdddd216a977eb75adb':'Ritar konturerna för de loggade kommandona ovanpå utdatafönstret. Listad visar varje kommando i loggarens vy nedan; markerade kommandon visas i gult. Endast markerade visar de valda kommandona och det som pekaren är över när markering vid pekning är aktiverad. Aktiva bildrutor kan innehålla tusentals kommandon.',
'84814258c8c03cee5a88fc446dfed051':'PocketStation: enhetens tillstånd i den här tillståndsfilen kan inte läsas av den här versionen.\n',
'84c943f1175a39e54c72c6b53045ae43':'%zu mätningar sparade, %llu förlorade på grund av buffertspill, %u cykler per 16 rader',
'84da6be91b269ea396871f9fe23e957d':'Reparationen misslyckades: målfilen är samma som källfilen.\n',
'8662d60533b7c0989cbefc0eee18635f':'GDB-server: uppspelning från ögonblicksbild %zu (cykel %llu) pausades i förtid vid pc %08x\n',
'8a28218c3d45ccb6035cc9f13fb8adcb':'Visa maskinvaruhändelser'
}
assert len(T)==50,len(T)
def sig(s):
 printf=re.findall(r'%(?:\d+\$)?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[A-Za-z]',s)
 return (sorted(printf),s.count('{}'),s.count('##{}'),s.count('\n'),s.count('\t'))
entries=[]
for sid,target in T.items():
 matches=[r for r in rows if r['string_id'].endswith(':s:'+sid)]
 if len(matches)!=1:raise ValueError(('source id',sid,len(matches)))
 r=matches[0]
 if r['target']:raise ValueError(('not empty',sid))
 if sig(r['source'])!=sig(target):raise ValueError(('format mismatch',sid,sig(r['source']),sig(target)))
 entries.append({**r,'target_new':target})
(D/'batch-002-reviewed.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n')
(D/'batch-002-targets.txt').write_text('\n'.join(e['target_new'] for e in entries)+'\n')
token=next(x.split('=',1)[1].strip() for x in Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
S=requests.Session();S.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
r=S.patch('https://rest.api.transifex.com/resource_translations',json={'data':[{'type':'resource_translations','id':e['translation_id'],'attributes':{'strings':{'other':e['target_new']}}} for e in entries]},timeout=120);r.raise_for_status()
S.headers['Accept']='application/vnd.api+json';receipts=[]
for e in entries:
 r=S.get('https://rest.api.transifex.com/resource_translations/'+e['translation_id'],timeout=60);r.raise_for_status();attrs=r.json()['data']['attributes'];got=(attrs.get('strings')or{}).get('other')
 if got!=e['target_new']:raise RuntimeError(('readback',e['translation_id']))
 receipts.append({'translation_id':e['translation_id'],'string_id':e['string_id'],'source':e['source'],'target':got,'readback_verified':True})
(D/'batch-002-readback.json').write_text(json.dumps({'project':'pcsx-redux','resource':'i18n/pcsx-redux.pot (main)','language':'l:sv','reviewed':len(entries),'updated':len(entries),'read_back':len(receipts),'rows':receipts},ensure_ascii=False,indent=2)+'\n')
print('UPDATED_AND_READ_BACK',len(receipts))
