import collections,json,subprocess,shutil,time
from pathlib import Path
import requests,polib
p=Path(__file__).resolve().parent
t=subprocess.check_output([shutil.which('secret-tool') or '/tmp/weblate-secret-tool/usr/bin/secret-tool','lookup','application','hosted-weblate','server','hosted.weblate.org'],text=True).strip()
s=requests.Session();s.headers['Authorization']='Token '+t
groups=collections.defaultdict(list);counts={}
for c in ['navigation','catalog','cleanup','follow','manage','onboarding','server','settings','shell','cli','dev']:
 r=s.get(f'https://hosted.weblate.org/api/translations/peach/{c}/sv/file/',params={'format':'po'},timeout=90,allow_redirects=False)
 r.raise_for_status()
 if r.is_redirect:raise RuntimeError('Unexpected redirect')
 po=polib.pofile(r.text);counts[c]=len(po)
 for e in po:
  if e.msgid and e.msgstr and not e.obsolete:groups[e.msgid].append(dict(component=c,key=e.msgctxt,sv=e.msgstr))
 time.sleep(2)
diff=[dict(source_zh=k,entries=v) for k,v in groups.items() if len({x['component'] for x in v})>1 and len({x['sv'].casefold().strip() for x in v})>1]
(p/'differences.json').write_text(json.dumps(diff,ensure_ascii=False,indent=2)+'\n')
(p/'counts.json').write_text(json.dumps(counts,indent=2)+'\n')
print('Cross-component differing source groups',len(diff))
