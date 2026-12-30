"""Verify the cached English index and the exact source of all nine proposals."""
import hashlib,json,lzma,re,sys,pathlib
root=pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from ddtp_refresh_debian_index import verify,INDEX
hashes=verify(INDEX/'InRelease')
digest=hashlib.sha256((INDEX/'Translation-en.xz').read_bytes()).hexdigest()
assert digest==hashes['main/i18n/Translation-en.xz']
proposals=[]
for name in ('ddtp-signed-followup','ddtp-signed-followup-2'):
 proposals+=json.loads((root/name/'proposals.json').read_text())
wanted={r['package']:r for r in proposals}
release=json.loads((root/'DDTP-signed-qa-status.json').read_text())['release_sha256']
inventory={}
for p in (root/'.ddtp-signed-qa'/release).glob('DDTP-signed-qa-inventory-???.json'):
 for r in json.loads(p.read_text()):
  if r['package'] in wanted:inventory[r['package']]=r
checks={}
with lzma.open(INDEX/'Translation-en.xz','rt') as f:
 for block in f.read().split('\n\n'):
  m=re.search(r'^Package: (.+)$',block,re.M)
  if not m or m[1] not in wanted:continue
  name=m[1];r=wanted[name];desc=block.split('Description-en: ',1)[1]
  short,_,long=desc.partition('\n')
  md5=re.search(r'^Description-md5: (.+)$',block,re.M)[1]
  norm=lambda s:' '.join(s.split())
  assert md5==inventory[name]['description_md5']
  assert norm(short)==norm(r['original_short']) and norm(long)==norm(r['original_long'])
  checks[name]={'description_md5':md5,'source_matches':True}
assert len(checks)==len(wanted)==9
report={'inrelease_sha256':hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest(),
 'translation_en_sha256':digest,'release_signature_verified':True,'packages':checks}
pathlib.Path(__file__).with_name('index-verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('Signed English descriptions verified:',len(checks))
