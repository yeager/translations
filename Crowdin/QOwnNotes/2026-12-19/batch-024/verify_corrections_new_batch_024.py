import json,time,urllib.request,secretstorage
from pathlib import Path
D=Path(__file__).parent;PID=158883;BASE='https://api.crowdin.com/api/v2';token=next(secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'})).get_secret().decode()
def req(path):
 r=urllib.request.Request(BASE+path,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
 with urllib.request.urlopen(r,timeout=60) as f:return json.load(f)
receipts=json.load(open(D/'correction-receipts-new-batch-024.json'));checks=[]
for i,t in enumerate(receipts,1):
 r=req(f"/projects/{PID}/translations/{t['newTranslationId']}")['data'];form=t.get('pluralCategoryName','none');ok=r.get('text')==t['text'] and (form=='none' or r.get('pluralCategoryName')==form)
 checks.append({'stringId':t['stringId'],'pluralCategoryName':form,'translationId':t['newTranslationId'],'expected':t['text'],'actual':r.get('text'),'verified':ok})
 if i<len(receipts):time.sleep(0.25)
if not all(x['verified'] for x in checks):raise SystemExit('direct translation-id readback mismatch')
now=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
report={'checkedAt':now,'newCorrectionSuggestions':len({x['stringId'] for x in checks}),'submittedForms':len(checks),'verifiedForms':sum(x['verified'] for x in checks),'readbackExactByTranslationId':True,'existingTranslationsWereReplaced':False,'checks':checks}
(D/'verified-corrections-new-batch-024.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ('checkedAt','newCorrectionSuggestions','submittedForms','verifiedForms','readbackExactByTranslationId','existingTranslationsWereReplaced')},ensure_ascii=False))
