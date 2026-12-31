import unittest
from unittest.mock import patch
from ddtp_changed_source_recovery import conflicting_receipt

class ConflictReceiptTest(unittest.TestCase):
 def test_only_exact_fetch_conflict(self):
  base=dict(status='needs_check_existing',reason='fetch_conflict',description_id=42)
  for change,expected in [({},True),({'description_id':43},False),
      ({'status':'saved_verified'},False),({'reason':'other'},False)]:
   with patch('ddtp_changed_source_recovery.latest_receipt',return_value=dict(base,**change)):
    self.assertEqual(bool(conflicting_receipt('example',42)),expected)
 def test_no_receipt(self):
  with patch('ddtp_changed_source_recovery.latest_receipt',return_value=None):
   self.assertIsNone(conflicting_receipt('example',42))

if __name__=='__main__':unittest.main()
