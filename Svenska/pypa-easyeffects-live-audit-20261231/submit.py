import sys,pathlib,json,time
sys.path.insert(0,str(pathlib.Path.cwd()/'local-l10n-review-20261228'))
from weblate_api import session,BASE,request
root=pathlib.Path(__file__).resolve().parent
result={}
for comp,name in [('packaging-python-org','pypa-packaging-python-org'),('warehouse','pypa-warehouse')]:
 path=root/(name+'-upload.po')
 with path.open('rb') as f:
  r=session.post(f'{BASE}/api/translations/pypa/{comp}/sv/file/',files={'file':('sv.po',f,'text/x-gettext-translation')},data={'method':'translate','conflicts':'ignore'},timeout=120)
 try:body=r.json()
 except ValueError:body={'text':r.text[:500]}
 result[comp]={'status':r.status_code,'response':body,'retry_after':r.headers.get('Retry-After')}
 (root/'submission.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 print(comp,r.status_code,flush=True)
 if r.status_code==429:
  print('Rate limited; stopping without retrying upload.',flush=True);break
 time.sleep(5)
