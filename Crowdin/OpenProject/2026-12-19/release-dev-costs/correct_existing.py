import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
D=Path(__file__).parent;PID=36223;BASE='https://api.crowdin.com/api/v2';cor=json.loads((D/'corrected-existing.json').read_text());assert len(cor)==1;r=cor[0];tid=int(r['translationIds'][0]);sid=int(r['stringId']);tok=next(secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'})).get_secret().decode()
def call(m,path,b=None):
 h={'Authorization':'Bearer '+tok,'Accept':'application/json','User-Agent':'l10n-review'};raw=None
 if b is not None:h['Content-Type']='application/json';raw=json.dumps(b,ensure_ascii=False).encode()
 req=urllib.request.Request(BASE+path,data=raw,method=m,headers=h)
 for i in range(8):
  try:
   with urllib.request.urlopen(req,timeout=60) as res:data=res.read();return res.status,json.loads(data) if data else {}
  except urllib.error.HTTPError as e:
   msg=e.read().decode(errors='replace')
   if e.code==429 or e.code>=500:time.sleep(max(float(e.headers.get('Retry-After','1')),min(60,2**i)));continue
   return e.code,{'error':msg[:1200]}
 raise RuntimeError('retry limit')
def rows(path):
 out=[];off=0
 while True:
  c,x=call('GET',path+('&' if '?' in path else '?')+f'limit=500&offset={off}');assert c==200,(path,c,x);part=[z.get('data',z) for z in x.get('data',[])];out.extend(part)
  if len(part)<500:return out
  off+=500;time.sleep(.4)
# Fresh component workflow, current source, exact old target, and approvals immediately before correction.
file=call('GET',f'/projects/{PID}/files/7625')[1]['data'];source=next(x for x in rows(f'/projects/{PID}/strings?fileId=7625') if int(x['id'])==sid);old=next(x for x in rows(f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE') if int(x['id'])==tid)
assert file.get('status')=='active' and file.get('workflowId') is None and source.get('text','').rstrip('\n')==r['source'].rstrip('\n') and old.get('text')==r['translationBefore']
approvals=rows(f'/projects/{PID}/approvals?translationId={tid}');assert not approvals,approvals
qa={'stringId':sid,'languageId':'sv-SE','text':r['translationAfter']};c,q=call('POST',f'/projects/{PID}/translations/validate-qa-checks',[qa]);assert c in (200,201),(c,q);issues=[x.get('data',x) for x in q.get('data',[])]
(D/'correction-preflight.json').write_text(json.dumps({'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'componentFileId':7625,'sourceCurrent':True,'oldTranslationId':tid,'oldText':old['text'],'approvalRecords':approvals,'qaHttp':c,'qaIssues':issues,'candidate':r['translationAfter']},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'candidate':r['translationAfter'],'approvalCount':len(approvals),'qaIssues':issues},ensure_ascii=False,indent=2))
# Directly correct the unapproved human translation; if Crowdin forbids editing it, submit a replacement suggestion instead.
time.sleep(1);c,res=call('PUT',f'/projects/{PID}/translations/{tid}',{'text':r['translationAfter']})
if c in (200,201):
 newtid=tid;state='updated-existing'
else:
 time.sleep(1);c,res=call('POST',f'/projects/{PID}/translations',{'stringId':sid,'languageId':'sv-SE','text':r['translationAfter'],'addToTm':False});assert c in (200,201),(c,res);d=res.get('data',res);d=d[0] if isinstance(d,list) else d;newtid=d.get('id');state='replacement-suggestion'
 if not newtid:
  m=[x for x in rows(f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE') if x.get('text')==r['translationAfter']];assert m;m=m[-1];newtid=m['id']
time.sleep(1);rc,rb=call('GET',f'/projects/{PID}/translations/{newtid}');row=rb.get('data',rb);assert rc==200 and row.get('text')==r['translationAfter'],(rc,rb)
assert any(int(x['id'])==int(newtid) and x.get('text')==r['translationAfter'] for x in rows(f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE'))
proof={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'stringId':sid,'identifier':r['identifier'],'oldTranslationId':tid,'newTranslationId':int(newtid),'state':state,'writeHttp':c,'directReadbackHttp':rc,'directReadbackExact':True,'candidate':r['translationAfter'],'activeAfter':None}
# Confirm row now used by the language-file projection.
proj=next(x for x in rows('/projects/36223/languages/sv-SE/translations?fileId=7625') if int(x['stringId'])==sid);proof['activeAfter']=proj.get('text');proof['effectiveInFileProjection']=proj.get('text')==r['translationAfter']
(D/'correction-receipt.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n');print(json.dumps(proof,ensure_ascii=False,indent=2));assert proof['effectiveInFileProjection']
