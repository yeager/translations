import json,urllib.request,secretstorage
PID=158883;BASE='https://api.crowdin.com/api/v2';tok=next(secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'})).get_secret().decode()
def get(path):
 q=urllib.request.Request(BASE+path,headers={'Authorization':'Bearer '+tok,'Accept':'application/json'})
 try:
  with urllib.request.urlopen(q) as r: return r.status,json.loads(r.read())
 except Exception as e:
  return getattr(e,'code',0),{'err':str(e)}
for path in [f'/projects/{PID}/translations?stringId=15202&languageId=sv-SE',f'/projects/{PID}/languages/sv-SE/translations?stringId=15202',f'/projects/{PID}/languages/sv-SE/translations?fileId=56']:
 c,d=get(path); print('\nPATH',path,'HTTP',c); print(json.dumps(d,ensure_ascii=False)[:5000])
