import json,re,keyring,requests
from pathlib import Path
D=Path(__file__).parent
p=D/'live-readback.json';live=json.loads(p.read_text());rows=live['rows']
refs=[]
for x in rows:
 m=re.fullmatch(r'\[%key:(.*?)%\]',x['source_core'] or '')
 if m:refs.append({'alias':x['key'],'owner':m.group(1)})
owners=sorted({x['owner'] for x in refs})
token=keyring.get_password('lokalise','api_token');assert token
s=requests.Session();s.headers.update({'X-Api-Token':token,'Accept':'application/json'})
base='https://api.lokalise.com/api2/projects/130246255a974bd3b5e8a1.51616605/keys'
found={}
for i in range(0,len(owners),20):
 part=owners[i:i+20];r=s.get(base,params={'filter_keys':','.join(part),'include_translations':1,'limit':500},timeout=60)
 r.raise_for_status()
 for k in r.json()['keys']:
  trs={x['language_iso']:x for x in k.get('translations',[])};found[k['key_name']['other']]={'key_id':str(k['key_id']),'key_names':k['key_name'],'en':trs.get('en',{}).get('translation'),'en_translation_id':str(trs['en']['translation_id']) if trs.get('en') else None,'sv':trs.get('sv',{}).get('translation'),'sv_translation_id':str(trs['sv']['translation_id']) if trs.get('sv') else None,'is_unverified':trs.get('sv',{}).get('is_unverified') if trs.get('sv') else None}
out=[]
for ref in refs:
 a=next(x for x in rows if x['key']==ref['alias']);o=found.get(ref['owner'])
 out.append({'alias_key':ref['alias'],'alias_key_id':a['key_id'],'alias_translation_id':a['swedish_translation_id'],'alias_en':a['source_lokalise'],'alias_sv':a['swedish'],'owner_key':ref['owner'],'owner':o,'english_matches':bool(o and a['source_lokalise']==o['en']),'swedish_matches':bool(o and a['swedish']==o['sv'])})
miss=sorted(set(owners)-set(found))
(D/'references-readback.json').write_text(json.dumps({'source_revision':live['source_revision'],'owners':found,'aliases':out,'missing_owners':miss},ensure_ascii=False,indent=2)+'\n')
print('aliases',len(out),'owners',len(found),'missing owners',miss,'English mismatches',sum(not x['english_matches'] for x in out),'Swedish mismatches',sum(not x['swedish_matches'] for x in out))
for x in out:
 if not x['english_matches'] or not x['swedish_matches']:print(x['alias_key'],'=>',x['owner_key'],'EN',x['alias_en'],'/',x['owner']['en'] if x['owner'] else None,'SV',x['alias_sv'],'/',x['owner']['sv'] if x['owner'] else None)
