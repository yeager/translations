import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text())
new={
'07d40631991ea2be999351cb3119c9b5':'Mask: ange %s, kontrollera %s',
'3744676540230d9290f724b0620896bc':'Ansluter en multitap till den här porten med handkontrollen i plats A. De övriga tre platserna tar bara emot indata från ett värdprogram via det delade bildskärmsminnet.',
'53c71976364dd99319856be491872d89':'Överhopp vid senaste ritningen: inget, alla rader ritades',
'55d34d5e57e2206f20036cfdab10f76f':'GPU-dumplogg',
'5dd19bf8fa6c40eec2b7e568df1f79e6':'Logg',
'83b28f749e9ae9a00d15e0148140f92f':'Hoppa över rader i 480i',
'98b7d7f3718101e4de225be71613080b':'Häv frysning för alla',
'a0677d7c576910f32154f94621a73c47':'Vertikalt visningsintervall: %d-%d',
'abb03b094f667b59e5eb9d3d2ed2228a':'Läs##{}',
'c5c94f9648fed60fd0502150b296fd98':'Skriv##{}',
'e37130fa1797479cd64f383e63d9ad8e':'Överhopp vid senaste ritningen: %s rader hoppades över',
'f2aaf752c15bff19c1e41a5471a95a23':'Överhopp vid senaste ritningen: ingen ritning sedan senaste återställningen eller ändring av trådning',
'f58b6164a14e482be4db9693d1ad9cf5':'Ritområdets förskjutning: %d, %d'
}
assert len(new)==13
entries=[]
for sid,target in new.items():
 r=next(r for r in rows if r['string_id'].endswith(':s:'+sid))
 entries.append({'translation_id':r['translation_id'],'string_id':r['string_id'],'source':r['source'],'old_target':r['target'],'target':target})
token=next(x.split('=',1)[1].strip() for x in Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':[{'id':e['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':e['target']}}} for e in entries]},timeout=120);r.raise_for_status();s.headers['Accept']='application/vnd.api+json'
for e in entries:
 r=s.get('https://rest.api.transifex.com/resource_translations/'+e['translation_id'],timeout=60);r.raise_for_status();got=r.json()['data']['attributes']['strings']['other']
 if got!=e['target']:raise RuntimeError(('readback',e['string_id']))
# Correct receipts and translated batch records so backup reflects final wording.
(D/'corrections-001.json').write_text(json.dumps({'project':'pcsx-redux','date':'2026-12-10','reviewed':len(entries),'read_back':len(entries),'rows':entries},ensure_ascii=False,indent=2)+'\n')
for n in range(1,5):
 f=D/f'batch-{n:03d}-reviewed.json'
 if not f.exists():continue
 data=json.loads(f.read_text())
 for x in data:
  hit=next((e for e in entries if e['string_id']==x['string_id']),None)
  if hit:x['target_new']=hit['target']
 f.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print('CORRECTED_AND_READ_BACK',len(entries))
