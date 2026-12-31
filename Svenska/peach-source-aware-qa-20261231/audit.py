import collections,json,polib,re,requests,subprocess,shutil,time
from pathlib import Path
p=Path(__file__).resolve().parent
repo=Path('/tmp/peach-source-review-20261231')
def flatten(d,prefix=''):
 out={}
 for k,v in d.items():
  if isinstance(v,dict):out.update(flatten(v,prefix+k+'.'))
  elif isinstance(v,str):out[prefix+k]=v
 return out
t=subprocess.check_output([shutil.which('secret-tool') or '/tmp/weblate-secret-tool/usr/bin/secret-tool','lookup','application','hosted-weblate','server','hosted.weblate.org'],text=True).strip()
s=requests.Session();s.headers['Authorization']='Token '+t
report={}
for c in ['navigation','catalog','cleanup','follow','manage','onboarding','server','settings','shell','cli','dev']:
 r=s.get(f'https://hosted.weblate.org/api/translations/peach/{c}/sv/file/',params={'format':'po'},timeout=90,allow_redirects=False)
 r.raise_for_status()
 if r.is_redirect:raise RuntimeError('Unexpected redirect')
 po=polib.pofile(r.text)
 try:
  en=flatten(json.loads((repo/f'resources/locales/en/{c}.json').read_text()))
  zh=flatten(json.loads((repo/f'resources/locales/zh-CN/{c}.json').read_text()))
 except FileNotFoundError:
  report[c]={'error':'Reference unavailable'};continue
 result={'total':len(po),'matched_source':0,'unmatched_source':0,'issues':[]}
 for e in po:
  if not e.msgctxt or zh.get(e.msgctxt)!=e.msgid or e.msgctxt not in en:
   result['unmatched_source']+=1;continue
  result['matched_source']+=1
  a=collections.Counter(re.findall(r'\{\{[^{}]+\}\}',en[e.msgctxt]))
  b=collections.Counter(re.findall(r'\{\{[^{}]+\}\}',e.msgstr))
  if a!=b:result['issues'].append({'key':e.msgctxt,'missing':list((a-b).elements()),'extra':list((b-a).elements())})
 report[c]=result
 time.sleep(2)
(p/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print({c:(v.get('matched_source'),len(v.get('issues',[])),v.get('error')) for c,v in report.items()})
