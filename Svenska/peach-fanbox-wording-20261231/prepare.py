import sys,json,pathlib
sys.path.insert(0,'local-l10n-review-20261228')
from weblate_api import request
p=pathlib.Path(__file__).resolve().parent
d=request('GET','/api/translations/peach/server/sv/file/',params={'format':'json'}).json()
key='labels.followSecrets.why.fanbox'
if key in d:obj,k=d,key
else:
 obj=d
 parts=key.split('.')
 for part in parts[:-1]:obj=obj[part]
 k=parts[-1]
old=obj[k]
new='Offentliga listor fungerar utan inloggning. När verifieringssidan hos FANBOX blockerar ett inlägg kan du använda en webbläsarsession för att hämta inläggets text, bilder och länkar till externa resurser.'
assert 'FANBOX verifieringssida' in old,old
obj[k]=new
(p/'upload.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
(p/'change.json').write_text(json.dumps({'key':key,'old':old,'new':new},ensure_ascii=False,indent=2)+'\n')
print(new)
