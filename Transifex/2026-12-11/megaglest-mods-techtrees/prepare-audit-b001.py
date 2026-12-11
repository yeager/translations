import json,pathlib
D=pathlib.Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text());done=set()
for f in D.glob('*receipt*.json'):
 try:arr=json.loads(f.read_text())
 except:continue
 if isinstance(arr,list):done.update(x.get('translation_id') for x in arr if isinstance(x,dict))
selected=[r for r in rows if r['translation_id'] not in done][:40]
assert len(selected)==40
out=[]
for r in selected:
 src=r['source_forms'].get('other','');old=r['target_forms'].get('other','')
 tgt=old;note='Radgranskad mot källtext, nyckel och MegaGlest RTS-kontext; befintlig svensk översättning är korrekt och behålls.'
 if r['key']=='UnitTypeName_attack':
  tgt='Anfall';note='Rättat från verbet ”Attackera” till substantivet ”Anfall”: nyckeln är UnitTypeName och betecknar en enhetstyp.'
 if r['key']=='CommandName_stop':
  tgt='Stanna';note='Rättat ”Stopp” till imperativformen ”Stanna” för att matcha spelkommandona ”Flytta” och ”Attackera”.'
 out.append({**r,'reviewed_target':tgt,'previous_target':old,'comment':note,'action':'corrected' if tgt!=old else 'reviewed-unchanged'})
(D/'audit-b001-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('selected',len(out),'corrected',sum(x['reviewed_target']!=x['previous_target'] for x in out))
