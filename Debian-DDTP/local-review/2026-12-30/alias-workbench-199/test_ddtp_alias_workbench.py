import unittest
import json,tempfile
from pathlib import Path
from unittest.mock import patch
from ddtp_alias_workbench import matching_draft,recent_unavailable,alias_order
class AliasDraftTests(unittest.TestCase):
 def test_cooldown(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'checks'
   rows=[dict(description_md5='a',package='pkg',status='unavailable',timestamp=100),
         dict(description_md5='b',package='other',status='verified',timestamp=100)]
   p.write_text(''.join(json.dumps(r)+'\n' for r in rows))
   with patch('ddtp_alias_workbench.CHECKS',p):
    self.assertEqual(recent_unavailable(101),{('a','pkg')})
    self.assertEqual(recent_unavailable(86501),set())
 def test_prefer_regular_package(self):
  self.assertLess(alias_order(('libfoo',)),alias_order(('gcc-aarch64-linux-gnu-base',)))
 def test_source_and_paragraph_identity(self):
  r=dict(original_short='library',original_paragraphs=['First part.','Second part.'],
         candidate_short='bibliotek',candidate_paragraphs=['Första delen.','Andra delen.'])
  self.assertTrue(matching_draft(r,'library',' First part.\n .\n Second part.'))
  self.assertFalse(matching_draft(r,'other library',' First part.\n .\n Second part.'))
  self.assertFalse(matching_draft(r,'library',' First part. Second part.'))
  r['candidate_paragraphs']=['Första delen.']
  self.assertFalse(matching_draft(r,'library',' First part.\n .\n Second part.'))
if __name__=='__main__':unittest.main()
