import unittest
from unittest.mock import patch
import ddtp_model_account_review as model

class SegmentChunkTests(unittest.TestCase):
 def test_all_segments_keep_original_order_and_labels(self):
  pairs=[('source '+str(i),'mål '+str(i)) for i in range(125)]
  calls=[]
  def request(part,account,labels=None):
   calls.append((part,labels))
   return [dict(index=i,verdict='equivalent',reason='Checked') for i in range(len(part))]
  with patch.object(model,'compare_segments_request',side_effect=request):
   result=model.compare_segments(pairs,'malin',labels=['pkg']*len(pairs))
  self.assertEqual([r['index'] for r in result],list(range(125)))
  self.assertEqual([p for part,_ in calls for p in part],pairs)
  self.assertTrue(all(len(part)<=8 for part,_ in calls))
  self.assertTrue(all(labels==['pkg']*len(part) for part,labels in calls))
 def test_oversized_segment_is_not_silently_truncated(self):
  with self.assertRaises(ValueError):
   model.compare_segments([('x'*2201,'y')],'axel')
