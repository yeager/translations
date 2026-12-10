import json,re,requests
from pathlib import Path
D=Path(__file__).parent;rows=json.loads((D/'live-rows.json').read_text())
T={
'c9665f0e74d4b546e9a2331e1512bd22':'Fånga inaktuella GTE-läsningar',
'c9ede381535be18ea89682c72dc3d1a5':'Per vertikalsynkronisering',
'cac9b9a57d4be0e7c6152d61e6f36034':'Z-förskjutning',
'ccac5a0cb82198ef94dad121afb9471d':'Aktiverar PocketStation-emulering för det här minneskortet. Om en BIOS-dump har angetts nedan startar emulatorn en riktig PocketStation-kärna och kör den via kortanslutningen. Annars används fördefinierade kommandosvar. Ange BIOS-filen innan du aktiverar emuleringen. Experimentell funktion.',
'ce46f77c2b847acc0b7e7aa0b92de961':'Läs in ersättningar...',
'ce547aae36ab9abf15804e449cbd9a91':'Frekvens för CD-ROM-läsfel (1 av N sektorer; 0 = av)',
'd26c6c57477f28d205fb11780a4b309a':'Verifierar EDC och ECC för varje sektor i läge 2\npå skivan och listar sektorer där värdena inte\nstämmer med data i skivavbildningen.\n\nBeräkningen kan ta tid och går betydligt snabbare\nom filerna cachelagras i förväg.',
'd3b3d27eb4defd053c4d7313f3945bbd':'Y-förskjutning',
'd5ffe5a15b2a60cb76cd7cb9d9227e9b':'Girning',
'd69bb21c91241cba9d43ba1a985d08cf':'Räknar hur många gånger varje VRAM-pixel påverkades under föregående bildruta med samma buffertar som värmekartan för överritning. Att läsa tillbaka värdena orsakar ett GPU-stopp för varje bildruta.',
'd7943cfe60187621dd0ac5d8e25d3745':'Tippning',
'd90ee927112b239b8fa18b9a4e9d7b15':'PocketStation: det gick inte att öppna kärnavbildningen %s; enheten startades inte.\n',
'd95374409ed9e948599b3ea23624b9a1':'Förstärkning',
'd9fdbd82d23404f87a3bd8dfa9ee1d5c':'Visade vertikalsynkroniseringar',
'dac64e4257f3844d2051bf8ab831228a':'Behandlar varje datasektor som enheten läser\nsom oläsbar med sannolikheten 1 på N, som om skivan vore repad eller dåligt bränd.\n0 stänger av funktionen.',
'dd18489ee665d852cc2a1ee7cafc3f41':'CRC: det gick inte att läsa sektor %u.\n',
'de9919300288e9fe7dd2f0097753dc64':'Stack %s: instruktionen vid 0x%08x flyttade $sp till 0x%08x, utanför [0x%08x, 0x%08x]\n',
'dfdf3fada1182c2ceb6bcf49c6dd8575':'Tillbaka',
'e1b4a60703be4eacb76f49b023211dcb':'Exportera SPU-dump',
'e33ad0b4db33ce89d32494822c860735':'%s vid 0x%08x läser GTE-registret %s %u som 0x%08x, innan skrivningen som sätter det till 0x%08x har hunnit fram\n',
'e52e42ad305af3a5befd12c892d6fcfc':'(inställningsmapp)',
'e6e42855066e7a3ae050b2c698021b14':'Zon',
'e7fce945243cd3ba6ecea9327a5b0195':'Ritområde',
'e8f37d0db06176e3c10d4cc64d16e2f6':'Plats %u: %s',
'ea02fd4ecf3e3c47abcb3f887d56b7bf':'Återställ',
'eb2005678ab6969f7b70f9bcb764b710':'Blandning',
'edab8f60e0a5080dbd5f283f9ed9cad0':'Profilerare',
'ee29831c02cbea42117018477f689ef9':'Egen %',
'ee305f302388b6e03d7dcc82ac351af4':'Resultaten genomsöktes som {}, och Nästa fortsätter att använda den typen. Värdetypen ovan gäller för nästa nya sökning.',
'ef5dec89fda6ffdef0096624a0af1ec3':'Reparationen misslyckades: det gick inte att öppna målfilen.\n',
'ef83f8cb33ad61a9f76fd07fde393cb7':'Kontrollera',
'f30c2aaf133341800be33968a2db2c7d':'spillvärde',
'f35333e6952439651403927e440eb58b':'underflöde',
'f3c041552305a657a643519d30123103':'Maskinvaruhändelser',
'f458d5dc6a117a77b76c5bfc4118b3f0':'%llu cykler, %.1f µs',
'f59a3fd8ddca4da99432b3d037ec0433':'Skriver dataspåret (spår 1) till en ny fil,\nmed synkroniseringsfältet, MSF, EDC och ECC för varje skadad sektor\nomräknade.',
'f89c69d2b07985fdd11a26f8e333c6b5':'Markerad',
'f8d99387ae6f9e43f9e137b542e812ef':' (register)',
'f906708aba1ef1f9b2e764c234b6ce3c':'Det gick inte att skapa rapportfilen %s\n',
'fa5d9d90fa0e1f9a2dfb70a6e3e60cd5':'Multitap-plats B ansluten till port 1',
'faa9c3603914179fe83be75335f30da5':'Spara pprof-data',
'facb022b9b0cd6e27a3dd518d2806e4b':'stämmer inte ({:+.0f} cent)',
'fb5a0e846f382e4f81b1c4daddcf6e4e':'Färg',
'fc9cbe3df408e5f2ff4238e13ec108a7':'note-on-händelser tappade, innehållet ändrat',
'fcdd4d8b637c2289d2c3dbed73e41204':'Profileraren kräver tolken. Stäng av dynarec i Konfiguration → Emulering och starta om.',
'fff442d9186e5e686696ed053c0be57b':'Multitap-plats D ansluten till port 2'
}
assert len(T)==46,len(T)
def sig(s):
 printf=re.findall(r'%(?:\d+\$)?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[A-Za-z]',s)
 braces=sorted(re.findall(r'\{[^{}]*\}',s))
 return (sorted(printf),braces,s.count('##{}'),s.count('\n'),s.count('\t'))
entries=[]
for sid,target in T.items():
 matches=[r for r in rows if r['string_id'].endswith(':s:'+sid)]
 if len(matches)!=1:raise ValueError(('source id',sid,len(matches)))
 r=matches[0]
 if r['target']:raise ValueError(('not empty',sid))
 if sig(r['source'])!=sig(target):raise ValueError(('format mismatch',sid,sig(r['source']),sig(target)))
 entries.append({**r,'target_new':target})
(D/'batch-004-reviewed.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n')
(D/'batch-004-targets.txt').write_text('\n'.join(e['target_new'] for e in entries)+'\n')
token=next(x.split('=',1)[1].strip() for x in Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
S=requests.Session();S.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
r=S.patch('https://rest.api.transifex.com/resource_translations',json={'data':[{'type':'resource_translations','id':e['translation_id'],'attributes':{'strings':{'other':e['target_new']}}} for e in entries]},timeout=120);r.raise_for_status()
S.headers['Accept']='application/vnd.api+json';receipts=[]
for e in entries:
 r=S.get('https://rest.api.transifex.com/resource_translations/'+e['translation_id'],timeout=60);r.raise_for_status();attrs=r.json()['data']['attributes'];got=(attrs.get('strings')or{}).get('other')
 if got!=e['target_new']:raise RuntimeError(('readback',e['translation_id']))
 receipts.append({'translation_id':e['translation_id'],'string_id':e['string_id'],'source':e['source'],'target':got,'readback_verified':True})
(D/'batch-004-readback.json').write_text(json.dumps({'project':'pcsx-redux','resource':'i18n/pcsx-redux.pot (main)','language':'l:sv','reviewed':len(entries),'updated':len(entries),'read_back':len(receipts),'rows':receipts},ensure_ascii=False,indent=2)+'\n')
print('UPDATED_AND_READ_BACK',len(receipts))
