import tempfile,unittest
from pathlib import Path
from ddtp_ordered_model_worker import comparison_group_lock
class ComparisonLocks(unittest.TestCase):
 def test_same_revision_excluded_unrelated_allowed(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp)
   a=(1,('alma','one','s','c'),{})
   b=(2,('alma','two','s','c'),{})
   with comparison_group_lock([a],'alma',root=root) as first:
    self.assertEqual(first,[a])
    with comparison_group_lock([a,b],'alma',root=root) as second:
     self.assertEqual(second,[b])
   with comparison_group_lock([a],'alma',root=root) as after:
    self.assertEqual(after,[a])
 def test_accounts_are_separate(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp)
   a=(1,('alma','one','s','c'),{})
   b=(1,('axel','one','s','c'),{})
   with comparison_group_lock([a],'alma',root=root):
    with comparison_group_lock([b],'axel',root=root) as other:
     self.assertEqual(other,[b])
if __name__=='__main__':unittest.main()
