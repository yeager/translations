import json,urllib.request
from html.parser import HTMLParser
from pathlib import Path
import yaml
base='https://gitlab.com/api/v4/projects/fdroid%2Ffdroid-website'
def fetch(url):
 with urllib.request.urlopen(url,timeout=30) as r:return r.read().decode()
def api(path):return json.loads(fetch(base+path))
class Page(HTMLParser):
 def __init__(self):super().__init__();self.lang=None;self.text=[];self.skip=0
 def handle_starttag(self,t,a):
  if t=='html':self.lang=dict(a).get('lang')
  if t in ('script','style'):self.skip+=1
 def handle_endtag(self,t):
  if t in ('script','style'):self.skip-=1
 def handle_data(self,d):
  if not self.skip and d.strip():self.text.append(d.strip())
mr=api('/merge_requests/1688')
changes=api('/merge_requests/1688/changes')
branch=api('/repository/branches/master')['commit']['id']
cfg=yaml.safe_load(fetch('https://gitlab.com/fdroid/fdroid-website/-/raw/'+branch+'/_config.yml'))
pipelines=api('/merge_requests/1688/pipelines')
pages={}
for url in ['https://f-droid.org/sv/','https://f-droid.org/sv/packages/','https://f-droid.org/en/']:
 p=Page();p.feed(fetch(url));pages[url]={'html_lang':p.lang,'first_text':p.text[:10]}
report={'master':branch,'swedish_in_master_languages':'sv' in cfg['languages'],
 'ci_languages':cfg['gitlab_ci_languages'],'mr':{k:mr.get(k) for k in ['state','draft','sha','web_url','title']},
 'mr_changes':[{'path':c['new_path'],'diff':c['diff']} for c in changes['changes']],
 'pipelines':[{k:p[k] for k in ['id','status']} for p in pipelines],
 'production':pages,'note':'HTTP 200 alone does not establish Swedish publication. Weblate was not queried.'}
Path('audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('Master Swedish:',report['swedish_in_master_languages'],'MR:',mr['state'],'production:',[v['html_lang'] for v in pages.values()])
