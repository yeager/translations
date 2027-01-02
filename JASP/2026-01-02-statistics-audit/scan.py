from pathlib import Path
import requests,json,polib,time,email.utils
p=Path(__file__).parent
s=requests.Session()
s.headers['Authorization']='Token '+(Path.home()/'.config/weblate/hosted.token').read_text().strip()
inventory=json.loads((p.parent/'jasp-batch-rebase-archive-20270102/jasp-live-inventory.json').read_text())
slugs=[x['slug'] for x in inventory if x['slug'].endswith('-r') and 'http' not in x]
out=[];status={}
for c in slugs:
 f=p/(c+'.po')
 if not f.exists():
  for _ in range(5):
   try:
    r=s.get(f'https://hosted.weblate.org/api/translations/jasp/{c}/sv/file/',timeout=20)
   except requests.RequestException as exc:
    print(c,'network retry',type(exc).__name__,flush=True)
    time.sleep(2**_)
    continue
   if r.status_code!=429:break
   h=r.headers.get('Retry-After','60')
   try:d=int(h)
   except ValueError:d=int(email.utils.parsedate_to_datetime(h).timestamp()-time.time())
   if d>120:raise RuntimeError('Rate limited; resume later')
   time.sleep(max(1,d))
  else:
   status[c]='network or rate limit exhausted';continue
  status[c]=r.status_code
  print(c,r.status_code,flush=True)
  if not r.ok:continue
  f.write_bytes(r.content)
 po=polib.pofile(str(f))
 for e in po:
  en=e.msgid.lower();sv=e.msgstr.lower()
  if not sv:continue
  reason=None
  if 'variance' in en and 'standardavvikelse' in sv and 'standard deviation' not in en and 'standard deviations' not in en:reason='variance vs standard deviation'
  if 'standard error' in en and 'standardavvikelse' in sv and 'standard deviation' not in en:reason='standard error vs standard deviation'
  if 'standard deviation' in en and 'standardfel' in sv and 'standard error' not in en:reason='standard deviation vs standard error'
  if 'confidence interval' in en and 'trovärdighetsintervall' in sv and 'credible' not in en:reason='confidence vs credible interval'
  if reason:out.append(dict(component=c,source=e.msgid,target=e.msgstr,reason=reason))
(p/'findings.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
(p/'status.json').write_text(json.dumps(status,indent=2)+'\n')
print('catalogs',len(list(p.glob('*.po'))),'findings',len(out))
for x in out:print(x['component'],x['reason'],repr(x['source'][:110]),repr(x['target'][:110]))
