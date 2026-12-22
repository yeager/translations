import json,requests
from pathlib import Path
D=Path(__file__).parent
env={k:v for line in Path.home().joinpath('.config/l10n/hosted-weblate.env').read_text().splitlines() if '=' in line for k,v in [line.split('=',1)]}
token=env['HOSTED_WEBLATE_TOKEN']; s=requests.Session(); s.headers.update({'Authorization':'Token '+token,'Accept':'application/json'})
base='https://hosted.weblate.org/api/'
url=base+'components/audiveris/globalmessages/translations/'
r=s.post(url,json={'language_code':'sv'},timeout=90)
(D/'create-response.json').write_text(json.dumps({'status':r.status_code,'body':(r.json() if r.headers.get('content-type','').startswith('application/json') else r.text)},ensure_ascii=False,indent=2)+'\n')
print('create',r.status_code)
if r.status_code not in (200,201,400,409): raise SystemExit('translation creation failed')
if r.status_code in (400,409):
 try:
  b=r.json()
  if 'already' not in json.dumps(b).lower() and 'exists' not in json.dumps(b).lower(): raise SystemExit('creation rejected: '+str(b))
 except ValueError: raise SystemExit('creation rejected')
u=base+'translations/audiveris/globalmessages/sv/file/'
f=D/'sv-globalmessages.properties'
with f.open('rb') as fp:
 r=s.post(u,data={'method':'translate','conflicts':'replace-translated','fuzzy':'process','background':'false'},files={'file':(f.name,fp,'text/plain')},timeout=180)
(D/'upload-response.json').write_text(json.dumps({'status':r.status_code,'body':r.json() if r.headers.get('content-type','').startswith('application/json') else r.text},ensure_ascii=False,indent=2)+'\n')
print('upload',r.status_code)
r.raise_for_status()
