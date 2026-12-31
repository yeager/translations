import io
import json
import unittest
from contextlib import nullcontext
from unittest.mock import patch
from ddtp_model_account_review import compare_segments

class ResponseTests(unittest.TestCase):
 def setUp(self):
  slot=patch('ddtp_model_http.model_slot',return_value=nullcontext())
  slot.start()
  self.addCleanup(slot.stop)
 def response(self,segments,finish='stop'):
  return io.BytesIO(json.dumps(dict(choices=[dict(finish_reason=finish,
      message=dict(content=json.dumps(dict(segments=segments))))])).encode())
 def test_complete_comparison_is_required(self):
  with patch('urllib.request.urlopen',return_value=self.response([
      dict(index=0,verdict='equivalent',reason='Datafiler och översättningar')])) as request:
   result=compare_segments([('Data files','Datafiler')],'axel')
  self.assertEqual(result[0]['verdict'],'equivalent')
  payload=json.loads(request.call_args.args[0].data)
  self.assertIn('genuinely ambiguous',payload['messages'][0]['content'])
 def test_partial_and_truncated_results_rejected(self):
  for response in (self.response([]),self.response([],finish='length')):
   with patch('urllib.request.urlopen',return_value=response),self.assertRaises(ValueError):
    compare_segments([('Data files','Datafiler')],'axel')
if __name__=='__main__':unittest.main()
