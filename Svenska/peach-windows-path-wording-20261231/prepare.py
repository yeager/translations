import sys,json,pathlib
sys.path.insert(0,'local-l10n-review-20261228')
from weblate_api import request
p=pathlib.Path(__file__).resolve().parent
d=request('GET','/api/translations/peach/settings/sv/file/',params={'format':'json'}).json()
key='pushDiscovery.invalidPasteHelp'
def find(d,k):
 if k in d:return d,k
 parts=k.split('.')
 for x in parts[:-1]:d=d[x]
 return d,parts[-1]
o,k=find(d,key);old=o[k]
path=chr(92).join(['%LOCALAPPDATA%','CloudDrive.WinUI','webhooks',''])
assert path in old and '\n' in old,repr(old)
new='Om skrivbordsappen för Windows visar ”Invalid” när du har klistrat in detta ska du spara det i katalogen '+path+' som en .toml-fil.'
o[k]=new
(p/'upload.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
(p/'change.json').write_text(json.dumps({'key':key,'old':old,'new':new},ensure_ascii=False,indent=2)+'\n')
print(new)
