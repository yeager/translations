import unittest
from ddtp_export_reviewed_batch import valid_comparison

class ExportComparisonTests(unittest.TestCase):
 def test_requires_full_two_pass_coverage(self):
  row={'original_long':' First paragraph.\n .\n Second paragraph.'}
  segments=[dict(index=i,verdict='equivalent',reason='Source comparison') for i in range(3)]
  record=dict(status='compared',model='qwen3-local',protocol='yeager-malin-source-v1',
              first=segments,second=segments)
  self.assertTrue(valid_comparison(row,record))
  self.assertFalse(valid_comparison(row,dict(record,second=segments[:2])))
  self.assertFalse(valid_comparison(row,dict(record,status='withdrawn')))
  self.assertFalse(valid_comparison(row,dict(record,second=[dict(s,verdict='uncertain') for s in segments])))

if __name__=='__main__':unittest.main()
