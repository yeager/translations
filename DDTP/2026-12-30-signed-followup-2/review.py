"""Compare signed English to Swedish. Prepare offline proposals only."""
import json,sys,pathlib,re
root=pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
release=json.loads((root/'DDTP-signed-qa-status.json').read_text())['release_sha256']
folder=root/'.ddtp-signed-qa'/release
remove={
 'aptitude':'Detta paket innehåller datafilerna',
 'clamav-freshclam':'Det här paketet hanterar främst systemkontot',
 'clamav-doc':'Det här paketet hanterar främst systemkontot',
 'qml-module-org-kde-kirigami2':'Detta paket innehåller datafilerna.',
 'libkf5wallet5':'Innehåller översättningsfilerna',
 'libkf6unitconversion6':'Detta paket innehåller översättningarna.',
 'libfontbox-java':'Detta paket innehåller version 2 av biblioteket.',
}
out=[]
for f in folder.glob('DDTP-signed-qa-inventory-???.json'):
 for r in json.loads(f.read_text()):
  name=r['package']
  if name not in remove:continue
  assert sha(r['original_short'],r['original_long'])==r['source_sha256']
  paras=re.split(r'\n[ \t]*\.[ \t]*\n',r['candidate_long'])
  kept=[p for p in paras if remove[name] not in p]
  assert len(kept)==len(paras)-1,(name,paras)
  long='\n .\n'.join(kept)
  row=dict(r,candidate_long=long,previous_sha256=candidate_sha(r),release_sha256=release,
   advisory_only=True,language_checked=True,second_pass_checked=False)
  if name=='qml-module-org-kde-kirigami2':
   row['candidate_short']='QtQuick-komponenter för mobila enheter'
  validate(row)
  assert not structure_issues(r['original_long'],long),(name,structure_issues(r['original_long'],long))
  assert not issues(row),(name,issues(row))
  out.append({k:row[k] for k in ('package','original_short','original_long','candidate_short','candidate_long','source_sha256','previous_sha256')})
assert len(out)==len(remove)
pathlib.Path(__file__).with_name('proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Source-compared proposals:',len(out))
