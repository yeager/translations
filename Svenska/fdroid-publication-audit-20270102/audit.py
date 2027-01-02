from pathlib import Path
import json,sys,time,subprocess,re,collections
import requests,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
out={}
r=requests.get('https://gitlab.com/api/v4/projects/fdroid%2Ffdroid-website/merge_requests/1688',timeout=60)
r.raise_for_status()
out['merge_request']={k:r.json().get(k) for k in ['state','draft','merge_status','sha','web_url']}
out['components']={}
for c in ['website-docs','website-pages','website-posts']:
 r=session.get(BASE+f'/api/components/f-droid/{c}/translations/',timeout=60)
 r.raise_for_status();j=r.json();v=j.get('results',j) if isinstance(j,dict) else j
 out['components'][c]={'swedish_present':any((x.get('language') or {}).get('code')=='sv' or x.get('language_code')=='sv' for x in v)}
 time.sleep(2)
out['production']={}
for path in ['/sv/','/sv/packages/']:
 r=requests.get('https://f-droid.org'+path,timeout=60)
 m=re.search(r'<html[^>]*lang=["\']([^"\']+)',r.text,re.I)
 out['production'][path]={'http':r.status_code,'html_language':m.group(1) if m else None}
out['timer']=subprocess.check_output(['systemctl','--user','is-active','fdroid-sv-po-upload.timer'],text=True).strip()
idx={}
for c in ['docs','pages','posts']:
 for e in polib.pofile(str(p.parent/f'fdroid-weblate-po-upload-20270101/website-{c}.sv.po')):
  if not e.obsolete:idx[(e.msgctxt,e.msgid)]=e.msgstr
counts=collections.Counter()
for f in p.parent.glob('fdroid-*20270102/changes.json'):
 try:rows=json.loads(f.read_text())
 except (ValueError,OSError):continue
 if not isinstance(rows,list):continue
 for row in rows:
  if not isinstance(row,dict) or not all(k in row for k in ['source','before','after']):continue
  key=(row.get('context'),row['source'])
  if key not in idx:continue
  v=idx[key]
  counts['after' if v==row['after'] else 'before' if v==row['before'] else 'different_revision']+=1
out['staged_review_comparisons']=dict(counts)
(p/'result.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False,indent=2))
