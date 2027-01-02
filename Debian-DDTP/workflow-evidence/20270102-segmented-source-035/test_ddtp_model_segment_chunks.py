import unittest
from unittest.mock import patch
import ddtp_model_account_review as model

class SegmentChunkTests(unittest.TestCase):
 def test_truncated_request_splits_without_losing_segments(self):
  pairs=[('source '+str(i),'mål '+str(i)) for i in range(5)]
  def request(part,account,labels=None):
   if len(part)>2:raise ValueError('incomplete model response')
   self.assertEqual(labels,['pkg']*len(part))
   return [dict(index=i,verdict='equivalent',reason=pair[0]) for i,pair in enumerate(part)]
  with patch.object(model,'compare_segments_request',side_effect=request):
   result=model.compare_segments(pairs,'malin',labels=['pkg']*5)
  self.assertEqual([r['index'] for r in result],list(range(5)))
  self.assertEqual([r['reason'] for r in result],[p[0] for p in pairs])

 def test_single_truncated_segment_is_not_accepted(self):
  with patch.object(model,'compare_segments_request',side_effect=ValueError('incomplete model response')):
   with self.assertRaises(ValueError):model.compare_segments([('a','b')],'malin')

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
 def test_large_aligned_list_retains_every_item(self):
  source='Heading\n'+''.join('  * item '+str(i)+' x'*100+'\n' for i in range(20))
  target='Rubrik\n'+''.join('  * sak '+str(i)+' y'*100+'\n' for i in range(20))
  parts=model.split_large_pair((source,target))
  self.assertEqual(''.join(p[0] for p in parts),source)
  self.assertEqual(''.join(p[1] for p in parts),target)
  def request(part,account,labels=None):
   return [dict(index=i,verdict='equivalent',reason='Checked') for i in range(len(part))]
  with patch.object(model,'compare_segments_request',side_effect=request):
   result=model.compare_segments([(source,target)],'malin')
  self.assertEqual(result[0]['verdict'],'equivalent')
  self.assertEqual(len(result[0]['subsegments']),len(parts))
 def test_unaligned_large_list_is_held(self):
  with self.assertRaises(ValueError):
   model.split_large_pair(('Heading\n  * '+'x'*2300,'Rubrik'))
