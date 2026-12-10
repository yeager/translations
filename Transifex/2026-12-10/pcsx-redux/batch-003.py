import json,re,requests
from pathlib import Path
D=Path(__file__).parent;rows=json.loads((D/'live-rows.json').read_text())
T={
'8a6311bb0e333ca6263e68c24db1ea95':'GDB-server: omvänd körning kräver felsökaren (använd -debugger)\n',
'8ba6668969320bc90526c2282bfa27b7':'Min',
'8e8f05e6e58f9e4e872ab38616223bf9':'Läs in maskinvaruhändelser',
'8eb642d03aaa630b2bccd9761c5a8238':'Rensningsfärg',
'9009469150eaca250174183e31618783':'Inga skadade sektorer hittades.',
'900b56270ae4e64f70017dea724a3cbd':'En dump på 16 KiB av PocketStations BIOS (kärna). Krävs för att starta en fysisk PocketStation; utan den använder minneskortet fördefinierade svar.',
'90d4c62896a3c36f9fbbf009c97a2cba':'Visa:',
'92465ce9fc7e5998e67b4167c3efe181':'Skriver dataspåret (spår 1) till en ny fil,\nmed synkroniseringsfältet och MSF-värdena för varje skadad sektor\nomräknade.',
'9389b40e656a4680d6595f32c71fbde7':'GDB-server: uppspelningen avvek. Förväntad paus vid cykel %llu, men den pausades vid %llu\n',
'93fc8bfe0a2963d4a30b3b4d7e57a839':'De {} samplingarna kräver fler SPU-samplingsrader än vad en SoundFont-kommentar rymmer. Rensa SPU-loggaren och spela in ett kortare intervall.',
'9551fd4741f78545fe94d557142a0169':'Återställ',
'9628ff546142389c35f70a2e4a947552':'Startvärde för CD-ROM-läsfel',
'99ff1fb40cfdcce825fa0b3cc696ab27':'Avflätning',
'9a2c8db8e4d0a01f37ece67a993f485e':'Handkontrollen kopplades från: {}',
'9ace3edeca16bb131b82974e3cdb70c3':'Max',
'9b1e53635f1900f390103fbef750413d':'Exportera SoundFont...',
'9c0c006e3d40997d3d82a3a5f1d407aa':'Visa profileraren',
'9dd79456fe0a0fc0415c4b5c3ab76c57':'Cykler',
'9fb75ab3ba0d15616997ac6355735abe':'Automatiska kolumner',
'9fe95cc12b9621fb2483ca603e20ea14':'Stopp',
'a0091b3490313aa1a008aa6723e9964c':'GDB-server: omvänd körning kräver tolken (använd -interpreter)\n',
'a29acc21d47c4f60d1319b9280d80a03':'Strikt maskinvara',
'a403343d6581dd5831ff85d02bc5a4a7':'SPU-oscilloskop',
'a50a889bd1bbf93a45f246a41086e1c4':'Efter volymen',
'a533d856ac93fad7c995b46e7f63e67f':'Omloppsdjup',
'a543fb71c1004122216c785f27655483':'Skriver dataspåret (spår 1) till en ny fil,\nmed synkroniseringsfältet och MSF-värdena för varje skadad sektor\nomräknade. Försöker även reparera data och ECC\nmed en felkorrigeringskod.',
'a5b13a99a0423f16f28c3d14cc5632f7':'Det gick inte att skriva {}',
'a787abc52db59cb862c0ad28029c6100':'Synkronisera om sektorer',
'a7e1af8196293b7c6121cd32db56b735':'Samplingarna vid {:05x} ({}) och {:05x} ({}) har samma signatur, {:016x}, men olika loopar. En SoundFont kan bara ersätta båda med samma sampling.',
'abd5daa77a4baea47365d9be1db749fd':'Det gick inte att skapa SPD-filen.',
'ac12e87efa1c28a5ae044db0e259eec6':'Handkontrollen ansluten: {} (port {})',
'aea0dd85b0077af1e38f0dad7ff08e9f':'Okänd handkontroll',
'aefd48be292b01d21382f8ef6b5a57fc':'Frikamera',
'b099e6bdebec940c1303f9306cdd3dcd':'Ingen entropi från värden tillgänglig för en begäran om slumptal från gästen: %s\n',
'b4279e89db4f7001582aa70b48b38d17':'Skärmbilden sparades i {}',
'b542e3e1593a5d3fea0ad53bddb90e57':'Spara Callgrind-rapport',
'b74424d91fa751eaf0881571893c18f6':'(manuellt)',
'b77c7301070db3746554bbd8aa19f4f9':'Utdata motsvarar',
'b851b0a9ec369166429bdca3b37b8435':'Ersatt',
'b8c75d0aecb3620a2bff5f1206665ed6':'%u pixlar, %llu beröringar, medelvärde %.2f, max %u',
'baa79a42ff18479a433ca0ef1d8de644':'1×: %u  2×: %u  3–4×: %u  5–8×: %u  9×+: %u',
'bd91dc84afd3a065dd36fbc09efbf493':'%d samplingar',
'be38155b68810e1506374f500a1a54bc':'{} byte exporterade.',
'bf6804d1f64fa20065c40805d91792d1':'Okänt SBI-postformat %u i %s; resten av filen ignoreras.\n',
'c052f88394fabe52d32ee91d873f86f8':'Spara maskinvaruhändelser',
'c0af74a323605442c004a75084d1535a':'stämmer ({:+.0f} cent)',
'c32223494f589b828830db52ed96265f':'Heap på stacken: minnet vid [0x%08x, 0x%08x] har allokerats inom stackens gränser [0x%08x, 0x%08x]; upptäcktes när instruktionen vid 0x%08x flyttade $sp\n',
'c48914139eff9bd204f9f218700eb7de':'lossad från dockan',
'c4f45d0de4022228ee0b43efac5f4723':'Gå till parallellportsredigeraren',
'c6aedf1165663c1750242ddf6bea18ff':'Väntar på vertikala synkroniseringar...'
}
assert len(T)==50,len(T)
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
(D/'batch-003-reviewed.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n')
(D/'batch-003-targets.txt').write_text('\n'.join(e['target_new'] for e in entries)+'\n')
token=next(x.split('=',1)[1].strip() for x in Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
S=requests.Session();S.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
r=S.patch('https://rest.api.transifex.com/resource_translations',json={'data':[{'type':'resource_translations','id':e['translation_id'],'attributes':{'strings':{'other':e['target_new']}}} for e in entries]},timeout=120);r.raise_for_status()
S.headers['Accept']='application/vnd.api+json';receipts=[]
for e in entries:
 r=S.get('https://rest.api.transifex.com/resource_translations/'+e['translation_id'],timeout=60);r.raise_for_status();attrs=r.json()['data']['attributes'];got=(attrs.get('strings')or{}).get('other')
 if got!=e['target_new']:raise RuntimeError(('readback',e['translation_id']))
 receipts.append({'translation_id':e['translation_id'],'string_id':e['string_id'],'source':e['source'],'target':got,'readback_verified':True})
(D/'batch-003-readback.json').write_text(json.dumps({'project':'pcsx-redux','resource':'i18n/pcsx-redux.pot (main)','language':'l:sv','reviewed':len(entries),'updated':len(entries),'read_back':len(receipts),'rows':receipts},ensure_ascii=False,indent=2)+'\n')
print('UPDATED_AND_READ_BACK',len(receipts))
