from pathlib import Path
import json,shutil,difflib
root=Path(__file__).resolve().parent
prior=root.parent/'karakeep-live-followup-20261231'
repo=Path.home()/'.cache/l10n/karakeep-review-20270101'
paths={'web':'apps/web/lib/i18n/locales/sv/translation.json','mobile':'apps/mobile/lib/i18n/locales/sv.json'}
edits={
 'onboarding.auto_tags_title':'Taggar läggs till automatiskt',
 'onboarding.lists_title':'Du bestämmer över listorna',
 'oauth.permissions.offline_access':'Fortsätta ha åtkomst utan att behöva be dig att logga in igen',
}
ledger=[]; patch=[]
def find(d,path):
 for k in path.split('.'):d=d[k]
 return d
def put(d,path,v):
 parts=path.split('.')
 for k in parts[:-1]:d=d[k]
 d[parts[-1]]=v
for area,path in paths.items():
 en=json.loads((prior/'inputs'/f'{area}-en.json').read_text())
 sv=json.loads((prior/'proposed'/path).read_text())
 upstream=json.loads((repo/path).read_text())
 for key,value in edits.items():
  try: source=find(en,key); old=find(sv,key)
  except (KeyError,TypeError):continue
  if old==value:continue
  ledger.append(dict(area=area,key=key,source=source,before=old,after=value))
  put(sv,key,value)
 out=root/'proposed'/path;out.parent.mkdir(parents=True,exist_ok=True)
 out.write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
 before=json.dumps(upstream,ensure_ascii=False,indent=2)+'\n'
 patch.extend(difflib.unified_diff(before.splitlines(True),out.read_text().splitlines(True),fromfile='a/'+path,tofile='b/'+path))
(root/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(root/'review.patch').write_text(''.join(patch))
print(len(ledger),'context changes')
