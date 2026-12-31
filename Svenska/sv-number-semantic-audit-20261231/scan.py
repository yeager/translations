import sys,pathlib,polib,json,re,time
r=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(r.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
pairs=[('hypha','hypha-core'),('noark','noark5'),('po4a','po4a-doc'),('pypa','warehouse'),('easyeffects','main'),('f-droid','f-droid'),('f-droid','fdroidserver'),('f-droid','website'),('f-droid','website-tutorials'),('f-droid','fdroiddata')]
out=[]
for project,component in pairs:
 for attempt in range(5):
  response=session.get(BASE+f'/api/translations/{project}/{component}/sv/file/',timeout=90)
  if response.status_code!=429:break
  time.sleep(min(300,max(1,int(response.headers.get('Retry-After','60')))))
 response.raise_for_status()
 (r/f'{project}-{component}.po').write_bytes(response.content)
 if not response.content.lstrip().startswith((b'#',b'msgid',b'msgctxt')):
  print(project,component,'not PO',flush=True);continue
 p=polib.pofile(response.content.decode())
 for e in p:
  if not e.msgid or not e.msgstr or e.obsolete or e.msgid_plural:continue
  # Numeric literals, excluding printf placeholders and HTML attributes.
  def nums(s):
   s=re.sub(r'%(\d+\$)?[-+#0 ]*\d*(?:\.\d+)?[a-zA-Z]','',s)
   s=re.sub(r'<[^>]+>','',s)
   return sorted(re.findall(r'(?<!\w)\d+(?:[.,]\d+)?(?!\w)',s))
  if nums(e.msgid)!=nums(e.msgstr):
   out.append({'project':project,'component':component,'context':e.msgctxt,'source':e.msgid,'target':e.msgstr})
 print(project,component,len(p),flush=True)
(r/'candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Candidates',len(out))
