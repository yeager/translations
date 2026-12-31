"""Prepare a three-way merge of the existing oMLX Swedish PR."""
from pathlib import Path
import subprocess,json,urllib.parse
r=Path(__file__).parent
def api(path):
 return json.loads(subprocess.check_output(['gh','api',path]))
def content(repo,path,ref):
 url='repos/'+repo+'/contents/'+urllib.parse.quote(path,safe='/')+'?ref='+ref
 p=subprocess.run(['gh','api',url,'-H','Accept: application/vnd.github.raw+json'],capture_output=True)
 if p.returncode:
  if b'404' in p.stderr:return None
  raise RuntimeError(p.stderr.decode()[:250])
 return p.stdout
repo='Niko1221/Strata';fork='yeager/Strata'
pr=api('repos/'+repo+'/pulls/10838')
head=pr['head']['sha'];base=api('repos/'+repo+'/branches/'+pr['base']['ref'])['commit']['sha']
ancestor=api('repos/'+repo+'/compare/'+base+'...yeager:'+head)['merge_base_commit']['sha']
files=api('repos/'+repo+'/pulls/10838/files?per_page=100')
assert len(files)==pr['changed_files']<=100
paths=[f['filename'] for f in files]
(r/'refs.json').write_text(json.dumps({'head':head,'base':base,'ancestor':ancestor,'paths':paths},indent=2)+'\n')
for i,path in enumerate(paths):
 d=r/str(i);d.mkdir(exist_ok=True)
 vals=[content(owner,path,ref) for owner,ref in [(repo,ancestor),(fork,head),(repo,base)]]
 for name,v in zip(('ancestor','ours','upstream'),vals):
  if v is not None:(d/name).write_bytes(v)
 a,o,u=vals
 if o==a:merged=u;status=0
 elif u==a or o==u:merged=o;status=0
 elif a is None:
  merged=None;status=99
 elif o is None or u is None:
  merged=None;status=99
 else:
  p=subprocess.run(['git','merge-file','-p',str(d/'ours'),str(d/'ancestor'),str(d/'upstream')],capture_output=True)
  merged=p.stdout;status=p.returncode
 if merged is not None:(d/'merged').write_bytes(merged)
 print(i,path,'conflicts',status,flush=True)
