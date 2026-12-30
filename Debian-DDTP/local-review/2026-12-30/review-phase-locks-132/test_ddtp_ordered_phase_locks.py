import fcntl
import tempfile
import unittest
from pathlib import Path
from ddtp_ordered_model_worker import account_lock_path

class PhaseLockTest(unittest.TestCase):
 def test_apply_and_compare_independent(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d)
   with account_lock_path(root,'alma','compare').open('a') as compare:
    fcntl.flock(compare,fcntl.LOCK_EX)
    with account_lock_path(root,'alma','apply').open('a') as apply:
     fcntl.flock(apply,fcntl.LOCK_EX|fcntl.LOCK_NB)
 def test_apply_serialized_per_account(self):
  root=Path('/tmp')
  self.assertEqual(account_lock_path(root,'alma','apply').name,'.ddtp-ordered-model-alma.lock')
  self.assertNotEqual(account_lock_path(root,'alma','apply'),account_lock_path(root,'axel','apply'))
if __name__=='__main__':unittest.main()
