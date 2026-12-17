import json,difflib,yaml
from pathlib import Path
P=Path(__file__).parent
source=yaml.safe_load((P/'en.yml').read_text())['en']; rows=json.loads((P/'all-current-strings-and-swedish.json').read_text())
def get(tree,key):
 c=tree
 for x in key.split('.'):c=c[x]
 return c
def setv(tree,key,val):
 parts=key.split('.');c=tree
 for x in parts[:-1]:c=c[x]
 c[parts[-1]]=val
sv=yaml.safe_load((P/'en.yml').read_text())['en']
index=[];missing=[]
for row in rows:
 key=row['identifier'];sourceval=get(source,key);trs=row['translations']
 if isinstance(sourceval,dict):
  target={}
  for cat in sourceval:
   matches=[x for x in trs if x.get('pluralCategoryName')==cat]
   target[cat]=max(matches,key=lambda x:int(x['id']))['text'] if matches else ''
  if any(v=='' for v in target.values()):missing.append({'stringId':row['stringId'],'identifier':key,'source':sourceval,'missingCategories':[k for k,v in target.items() if not v]})
  setv(sv,key,target);index.append({'stringId':row['stringId'],'identifier':key,'source':sourceval,'translation':target})
 else:
  matches=[x for x in trs if x.get('pluralCategoryName') is None]
  target=max(matches,key=lambda x:int(x['id']))['text'] if matches else ''
  if not target:missing.append({'stringId':row['stringId'],'identifier':key,'source':sourceval})
  setv(sv,key,target);index.append({'stringId':row['stringId'],'identifier':key,'source':sourceval,'translation':target})
(P/'sv-current-from-api.yml').write_text(yaml.safe_dump({'sv':sv},allow_unicode=True,sort_keys=False,width=1000))
(P/'current-file-index.json').write_text(json.dumps({'visibleStrings':len(index),'translatedStringIds':sum(bool(x['translations']) for x in rows),'missing':missing,'strings':index},ensure_ascii=False,indent=2)+'\n')
print('strings',len(index),'forms',sum(len(x['translation']) if isinstance(x['translation'],dict) else 1 for x in index),'missing',json.dumps(missing,ensure_ascii=False,indent=2))
for x in index:
 if x['identifier'] in ('attributes.github','attributes.repository','text_deploy_target_api_key_info','text_github_webhook_secret_info') or 'github_pull_request' in x['identifier']:print(x['identifier'],repr(x['source']),'->',repr(x['translation']))
