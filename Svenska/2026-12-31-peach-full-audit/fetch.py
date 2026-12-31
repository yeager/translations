import requests,subprocess,json,pathlib,time,datetime
p=pathlib.Path(__file__).parent
token=subprocess.check_output(['/home/yeager/.local/bin/secret-tool','lookup','application','hosted-weblate','server','hosted.weblate.org'],text=True).strip()
s=requests.Session();s.headers['Authorization']='Token '+token
for c in ['navigation','cleanup','follow','onboarding','settings','shell','cli','catalog','manage','server','dev']:
 r=s.get('https://hosted.weblate.org/api/translations/peach/'+c+'/sv/file/',params={'format':'po'},timeout=45,allow_redirects=False)
 if r.status_code==429:
  print('Rate limited',r.headers.get('Retry-After'));break
 r.raise_for_status()
 (p/'inputs'/(c+'.po')).write_bytes(r.content)
 path=('scripts/locales/en/dev.json' if c=='dev' else 'resources/locales/en/'+c+'.json')
 data=subprocess.check_output(['git','-C','/tmp/peach-source-review-20261230','show','HEAD:'+path])
 (p/'inputs'/(c+'-en.json')).write_bytes(data)
 print(c,len(r.content),flush=True)
 time.sleep(1)
