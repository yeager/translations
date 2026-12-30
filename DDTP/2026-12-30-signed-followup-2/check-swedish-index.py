"""Compare the nine proposals with the signed Debian Swedish index."""
import json,bz2,hashlib,re,pathlib,sys
root=pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from ddtp_refresh_debian_index import verify,INDEX
from ddtp_queue_review_corrected import canon
hashes=verify(INDEX/'InRelease')
digest=hashlib.sha256((INDEX/'Translation-sv.bz2').read_bytes()).hexdigest()
assert digest==hashes['main/i18n/Translation-sv.bz2']
proposals=[]
for name in ('ddtp-signed-followup','ddtp-signed-followup-2'):
 proposals+=json.loads((root/name/'proposals.json').read_text())
wanted={r['package']:r for r in proposals}
release=json.loads((root/'DDTP-signed-qa-status.json').read_text())['release_sha256']
old={r['package']:r for f in (root/'.ddtp-signed-qa'/release).glob('DDTP-signed-qa-inventory-???.json')
 for r in json.loads(f.read_text()) if r['package'] in wanted}
results={n:{'state':'absent_from_index'} for n in wanted}
with bz2.open(INDEX/'Translation-sv.bz2','rt') as f:
 for block in f.read().split('\n\n'):
  m=re.search(r'^Package: (.+)$',block,re.M)
  if not m or m[1] not in wanted:continue
  name=m[1];r=wanted[name];md5=re.search(r'^Description-md5: (.+)$',block,re.M)[1]
  if md5!=old[name]['description_md5']:continue
  desc=block.split('Description-sv: ',1)[1]
  short,_,long=desc.partition('\n')
  same=lambda a,b:canon(a)==canon(b)
  state=('proposal' if same(short,r['candidate_short']) and same(long,r['candidate_long'])
      else 'signed_candidate' if same(short,old[name]['candidate_short']) and same(long,old[name]['candidate_long'])
      else 'other_translation')
  results[name]={'state':state,'description_md5':md5}
report={'translation_sv_sha256':digest,'release_signature_verified':True,'packages':results}
pathlib.Path(__file__).with_name('swedish-index-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(results,indent=2))
