import time
import unittest
from unittest.mock import Mock,patch
from ddtp_send_parallel import FetchPending,FetchUnavailable,submit_new,wait_for_translation_form
from ddtp_revision_selection import already_done
from ddtp_queue_correct_worker import candidate_sha

PENDING='Fetching package example for translation, please wait...'

class FetchPendingTests(unittest.TestCase):
 def test_wait_observes_without_refetching(self):
  client=Mock();client._request.side_effect=[(200,PENDING),(200,'ready')]
  with patch('ddtp_send_parallel.time.sleep') as sleep:
   self.assertEqual(wait_for_translation_form(client,'form',200,PENDING),(200,'ready'))
  self.assertEqual(client._request.call_count,2);self.assertEqual(sleep.call_count,2)

 def test_missing_form_fetches_once_then_defers_without_post(self):
  client=Mock();client._request.return_value=(200,PENDING)
  with patch('ddtp_send_parallel.time.sleep'),patch('ddtp_send_parallel.paced_write',return_value=(200,'Fetched')) as write:
   with self.assertRaises(FetchPending):
    submit_new(client,dict(package='example'),42)
  write.assert_called_once()
  self.assertIn('/fetch?package=42',write.call_args.args[1])

 def test_fetching_without_suffix_uses_known_id_once(self):
  client=Mock();client._request.return_value=(200,'Fetching package example')
  with patch('ddtp_send_parallel.time.sleep'),patch('ddtp_send_parallel.paced_write',return_value=(200,'Fetched')) as write:
   with self.assertRaises(FetchPending):
    submit_new(client,dict(package='example'),42)
  write.assert_called_once()
  self.assertIn('/fetch?package=42',write.call_args.args[1])
  self.assertEqual(client._request.call_count,5)

 def test_form_unavailable_does_not_trigger_fetch(self):
  client=Mock();client._request.return_value=(503,'Service unavailable')
  with patch('ddtp_send_parallel.paced_write') as write:
   with self.assertRaises(FetchUnavailable):
    submit_new(client,dict(package='example'),42)
  write.assert_not_called()

 def test_form_with_fetching_text_is_not_pending(self):
  form='<input name="short"><textarea name="long">Fetching package example</textarea>'
  client=Mock()
  self.assertEqual(wait_for_translation_form(client,'form',200,form),(200,form))
  client._request.assert_not_called()

 def test_retry_bound_to_revision_and_cooldown(self):
  row=dict(package='example',description_id=42,source_sha256='abc',
           candidate_short='Exempel',candidate_long='Text')
  previous=dict(status='package_needs_check',description_id=42,source_sha256='abc',
   candidate_sha256=candidate_sha(row),reason='Translation form still fetching; defer this package',
   timestamp=time.time()-3601)
  self.assertFalse(already_done(row,{'example':previous},{}))
  self.assertTrue(already_done(row,{'example':dict(previous,timestamp=time.time())},{}))
  self.assertTrue(already_done(row,{'example':dict(previous,description_id=43)},{}))
  self.assertTrue(already_done(row,{'example':dict(previous,status='attempt_started')},{}))
  self.assertTrue(already_done(row,{'example':dict(previous,reason='submit HTTP 503')},{}))
  self.assertTrue(already_done(row,{'example':dict(previous,candidate_sha256='different')},{}))

if __name__=='__main__':unittest.main()
