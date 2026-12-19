import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
D=Path(__file__).parent;PID=158883;BASE='https://api.crowdin.com/api/v2';token=next(secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'})).get_secret().decode()
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 h={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'}
 for n in range(7):
  q=urllib.request.Request(BASE+path,data=data,method=method,headers=h)
  try:
   with urllib.request.urlopen(q,timeout=60) as r:
    x=r.read();return json.loads(x) if x else {}
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:500]}')
 raise RuntimeError('retry limit '+path)
rows=req('/projects/158883/languages/sv-SE/translations?stringIds=30407').get('data',[])
rows=[x.get('data',x) for x in rows]
assert len(rows)==1,rows
row=rows[0]; old=row.get('text') or row.get('translation'); assert old=='Infoga Nextcloud Deck-kortlänkar',old
assert row.get('approvalsCount',0)==0, row
id=row.get('translationId',row.get('id'));deleted=req(f'/projects/158883/translations/{id}','DELETE')
new=req('/projects/158883/translations','POST',{'stringId':'30407','languageId':'sv-SE','text':'Infoga länkar till Nextcloud Deck-kort'}).get('data',{})
read=req('/projects/158883/languages/sv-SE/translations?stringIds=30407').get('data',[])
read=[x.get('data',x) for x in read]
assert len(read)==1 and read[0].get('text',read[0].get('translation'))=='Infoga länkar till Nextcloud Deck-kort',read
(D/'correction-receipt-new-batch-039-30407.json').write_text(json.dumps({'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'stringId':'30407','oldTranslationId':id,'oldText':old,'deleted':True,'newTranslationId':new.get('id'),'newText':read[0]['text'],'verified':True},ensure_ascii=False,indent=2)+'\n')
print('30407 corrected and exact server readback verified')
