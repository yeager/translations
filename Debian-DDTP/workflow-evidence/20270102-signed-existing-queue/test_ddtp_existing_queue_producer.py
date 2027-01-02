import hashlib
from unittest.mock import patch, MagicMock
from ddtp_verify_owner_description_md5 import matching_signed_description
from ddtp_existing_queue_producer import eligible
from ddtp_queue_correct_worker import sha,candidate_sha

def test_bounded_signed_identity():
 md5=hashlib.md5(b'short\n body\n').hexdigest()
 listing='ddt.cgi?desc_id=123'
 body='<pre>Source: pkg\nDescription: short\n body\n</pre> This Description is in forky'
 def response(url,**kwargs):
  ctx=MagicMock()
  ctx.__enter__.return_value.read.return_value=(listing if 'package=' in url else body).encode()
  return ctx
 with patch('urllib.request.urlopen',side_effect=response),patch('time.sleep'):
  assert matching_signed_description('pkg','short','body',md5)==(123,md5)
  try: matching_signed_description('pkg','short','body','bad')
  except ValueError: pass
  else: raise AssertionError('Mismatched signed hash accepted')

def test_existing_revision_excluded():
 r=dict(package='pkg',owner='yeager',original_short='source',original_long='body',
        candidate_short='mål',candidate_long='text')
 r['source_sha256']=sha(r['original_short'],r['original_long'])
 c=candidate_sha(r);s=r['source_sha256']
 assert not eligible(r,{}, {('pkg',s,c)}, {'pkg':{'abc'}})
 assert not eligible(r,{'pkg':dict(source_sha256=s,candidate_sha256=c)},set(),{'pkg':{'abc'}})
 assert not eligible(dict(r,owner='other'),{},set(),{'pkg':{'abc'}})
 assert not eligible(r,{},set(),{'pkg':{'abc','def'}})
