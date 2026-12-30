"""Offline proposals based on the signed English source. No publication."""
import json,sys,pathlib,textwrap,re
root=pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
release=json.loads((root/'DDTP-signed-qa-status.json').read_text())['release_sha256']
folder=root/'.ddtp-signed-qa'/release
names={'php8.6-imagick','gcc-17'}
out=[]
for f in folder.glob('DDTP-signed-qa-inventory-???.json'):
 for r in json.loads(f.read_text()):
  if r['package'] not in names:continue
  assert sha(r['original_short'],r['original_long'])==r['source_sha256']
  # The signed English describes the compiler or extension itself.
  # The second Swedish paragraph describes a different package.
  assert ' .\n' in r['candidate_long']
  long=re.split(r'\n[ \t]*\.[ \t]*\n',r['candidate_long'])[0]
  assert ('C-korskompilator' if r['package']=='gcc-17' else 'standardversionen av PHP') in r['candidate_long'][len(long):]
  row=dict(r,candidate_long=long,previous_sha256=candidate_sha(r),release_sha256=release,
    advisory_only=True,language_checked=True,second_pass_checked=False,
    review_note='Det andra svenska stycket saknar motsvarighet i den signerade engelska källtexten.')
  validate(row)
  assert not structure_issues(row['original_long'],long),structure_issues(row['original_long'],long)
  assert not issues(row),issues(row)
  out.append({k:row[k] for k in ('package','original_short','original_long','candidate_short','candidate_long','source_sha256','previous_sha256','review_note')})
assert len(out)==len(names)
pathlib.Path(__file__).with_name('proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Source-compared proposals:',len(out))
