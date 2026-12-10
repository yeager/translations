import json,re,requests,time
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text()); byid={r['translation_id']:r for r in rows}
T={
'00ac215bf4bf1f41def22c4f64704f81':'{} ersättningar lästes in, {} samplingar hoppades över eftersom deras namn inte motsvarar någon signatur eller SPU-samplingsrad.',
'013da89f597e73563332c69a5edcb82e':'Reparera sektorer',
'0555d32dc5c4f7d80dfc26c31135d5c7':'Utan tonhöjd',
'05b8985b2a482aabe7a8c33a12df9661':'Multitap-plats D ansluten till port 1',
'0733a263d455f3b8d5500fa0bf5556ac':'Djup %u, anropsstackens djup %u',
'0a68ff4130ddfb137cf156baf3d2d257':'Huvudminnet och ljudminnet fylls med\ndet här värdet vid start och vid en hård återställning.\nPå riktig maskinvara avtar minnesinnehållet med tiden,\noch det behöver inte vara 0 vid kallstart.\nDen här inställningen är användbar vid felsökning,\neftersom den gör det lättare att upptäcka olästa minnesvärden som inte har initierats och som kan\norsaka problem i vissa fall.\n',
'0acf61ca0bf0c906fab2b909cd8b3768':'Visa frikamera',
'0b1fd2f9478d8e4efb30bac34e29113c':'Inga händelser har spelats in. Markera en källa och kör.',
'0c1fbdb60fc3442f05a7e40b1db3efb8':'Egen',
'0c34ed89766b8d3d13a0fafeeb794a49':'Gränsen har nåtts, inspelningen har stoppats.',
'0e0401ef2d86da01eaf40706ef829d01':'Gå till BIOS-redigeraren',
'0e14c7023a9a4606073001566cf453f6':'Reparationen misslyckades: det gick inte att skriva till målfilen.\n',
'0e4979a8c3d1e03d2c10548d085d1f56':'Överritningsstatistik',
'0ee57e93cb466b10e1504aa91a2a11e8':'Listad',
'1062257973d31a8883c9b79fa745f439':'PocketStation-skärm',
'10ae0ff05d96569f3da62870d35fc83a':'Exportera SoundFont',
'12ee63d38afb3e38335dbd0b1e44d356':'Lossa från fönsterdockan',
'14b4676aee5098e15ff637faba1b2d53':'Visa PSYQo-scope-profileraren',
'151c3aad15f8d1f313d24b3f20f0e6ce':'Rulla',
'17181566d7348e227266f09fda2b37bd':'Utlös vid stigande flank',
'17fac81145968762b9121dab233c9596':'Läs in ersättande SoundFont',
'188f9c3a292b3e6bf6596c1012d62365':'Inkluderande',
'1b320a3767c8d613bda5ba94b2db9a27':'Exportera SPD...',
'1f11936e9065d366224124cb27c46a44':'Samma startvärde och samma lässekvens\nväljer samma sektorer, så en misslyckad körning kan spelas upp igen.',
'212e6a9077264458bf588a6ca16f3166':'PocketStation: tillståndsfilen innehåller en enhet i plats %i, men den platsen saknar en enhet.\n',
'21e236be209df5812106a6b55fcc806a':'Multitap-plats B ansluten till port 2',
'22bac93ebcd57e7287e3fe27f7953ddc':'Välj PocketStation-BIOS',
'23e9e7ad744f9f7cbf16665e9024d7a2':'Visa SPU-rösternas oscilloskop',
'2444bbc9b58e4d0108bd4f4a895ad481':'inget slut',
'24eafe1c447e2afbe4800451f6751c9b':'Gå till maskinvaruregisterredigeraren',
'27b727ab56a90e1719927ee50d95fdcb':'Fönster',
'295e9ee703af9aa5093b0bde054927f1':'Verifiera EDC/ECC',
'2b602c0b84c83eaaada9421a43502d44':'Skrev {}',
'3060d8d3d2f802e90b8a1243af6d210b':'Lägger till en extra kameratransform för varje RTPS och RTPT. Spelet gör fortfarande synlighetsurval och sortering med sin egen kamera, så stora förflyttningar kan få objekt att ploppa fram och bort eller ritas i fel ordning.',
'30b1b22283e7ef4bfd4bb7446cfd25b0':'PSYQo-scope-profilerare',
'31830445dc54c5253f8896eac342815a':'X-förskjutning',
'3491482d0b5f5dc5b178696dccac28c2':'dockad i PlayStation',
'365d98310855906c2e22d9a6ee89f6c1':'GDB-server: Omvänd körning spelas upp från bakåtslingans buffert, men den är avstängd (RewindInterval är 0)\n',
'3888a80749951fa5940f407674eb5153':'Gör så att emulatorn misslyckas på samma sätt som en riktig konsol\nså att spelets felhantering kan testas.\nAv som standard; alternativen nedan\nanvänds bara när detta är aktiverat.',
'3b21ebf5c4b5278bd0b4158b68c975d3':', roterad',
'3c0581474f6268486ebf1c32a1a843ec':'Handkontrollen kopplades från: {} (port {})',
'3cd64a9e1a7f9cb0bac5a73e90b38ad7':'Läs in en SoundFont där samplingarnas namn är signaturer, till exempel en redigerad export. När en sampling med matchande signatur startas spelas ersättningssamplingen i stället; originalet fortsätter att köras i bakgrunden men hörs inte. Ersättningssamplingen stäms utifrån grundton och tonhöjdskorrigering så att den låter som originalet. Originalets tonhöjd mäts på samma sätt som vid exporten.',
'3d27ff1c706473653eb6b7310ecc2de1':'Multitap-plats C ansluten till port 1',
'3e0b7b346257c38199bf9b8ea773845f':'EDC/ECC: det gick inte att läsa sektor %u.\n',
'403ba7fe7353d7b8f80883bb2d3e46c0':'Det gick inte att läsa in minneskortet %s: %s\n',
'41c079063a1d413a66c1f5c2fc78be7c':'Grundtonerna hämtas från varje samplings grundfrekvens vid tonhöjd 1000h (44 100 Hz), där ton 69 = 440 Hz = A4. Kontrollkolumnen jämför med de tonhöjder som spelet anger när samplingarna spelas. Om de skiljer sig åt behöver du lyssna och bedöma.',
'42495d071619ecde5269e82c31716719':'Anrop',
'434a2dfcda08a397e99dbf9b7ae21c82':'Spela in:',
'44d7c7c6df2468323cd22619decf2875':'Det gick inte att skriva hela SPD-filen.',
'45c7eb266287add9b5f6c16ca5d85492':'Ingen PocketStation-enhet.\nAktivera PocketStation-läget för en minneskortplats\noch ange sökvägen till PocketStation-BIOS i inställningarna för att skapa en enhet.'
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
# Local save first, preserving API snapshot and a review receipt.
(D/'batch-001-reviewed.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n')
(D/'batch-001-targets.txt').write_text('\n'.join(e['target_new'] for e in entries)+'\n')
# Apply with JSON:API bulk and verify each translation by ID.
token=next(x.split('=',1)[1].strip() for x in Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
S=requests.Session();S.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
for off in range(0,len(entries),50):
 r=S.patch('https://rest.api.transifex.com/resource_translations',json={'data':[{'type':'resource_translations','id':e['translation_id'],'attributes':{'strings':{'other':e['target_new']}}} for e in entries[off:off+50]]},timeout=120);r.raise_for_status()
S.headers['Accept']='application/vnd.api+json';receipts=[]
for e in entries:
 r=S.get('https://rest.api.transifex.com/resource_translations/'+e['translation_id'],timeout=60);r.raise_for_status();attrs=r.json()['data']['attributes'];got=(attrs.get('strings')or{}).get('other')
 ok=got==e['target_new']
 if not ok:raise RuntimeError(('readback',e['translation_id']))
 receipts.append({'translation_id':e['translation_id'],'string_id':e['string_id'],'source':e['source'],'target':got,'readback_verified':True})
(D/'batch-001-readback.json').write_text(json.dumps({'project':'pcsx-redux','resource':'i18n/pcsx-redux.pot (main)','language':'l:sv','reviewed':len(entries),'updated':len(entries),'read_back':len(receipts),'rows':receipts},ensure_ascii=False,indent=2)+'\n')
print('UPDATED_AND_READ_BACK',len(receipts))
