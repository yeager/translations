import copy
import hashlib
import json
from ddtp_existing_queue_index import validated_rows
from ddtp_queue_correct_worker import sha,candidate_sha

def fixture():
 r=dict(package='test',description_id=5,description_md5='abc',original_short='source',
        original_long='body',candidate_short='mål',candidate_long='text')
 r['source_sha256']=sha(r['original_short'],r['original_long'])
 key=dict(source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r))
 raw=json.dumps([r]).encode()
 audit=json.dumps([dict(package='test',owner='yeager',observed_at=1,**key)]).encode()
 h=lambda b:hashlib.sha256(b).hexdigest()
 proof=dict(read_only=True,batch_sha256=h(raw),audit_sha256=h(audit),
            packages={'test':dict(owner='yeager',description_id=5,observed_at=2,
                                  public_description_md5='abc',**key)})
 qa=dict(batch_sha256=h(raw),rows=[dict(package='test',all_five_reports_current=True,lint_errors=0,**key)])
 return raw,proof,audit,qa,{'test':{'abc'}}

def test_valid():
 assert len(validated_rows(*fixture()))==1

def test_reject_changed_evidence():
 for field in ('owner','description_id','source_sha256','candidate_sha256','public_description_md5'):
  args=list(fixture());args[1]['packages']['test'][field]='changed'
  assert not validated_rows(*args)
 args=list(fixture());args[3]['rows'][0]['lint_errors']=1
 assert not validated_rows(*args)
 args=list(fixture());args[4]={}
 assert not validated_rows(*args)
 args=list(fixture());args[2]+=b' '
 assert not validated_rows(*args)
