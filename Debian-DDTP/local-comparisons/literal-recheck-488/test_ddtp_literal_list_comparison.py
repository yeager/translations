import unittest
from ddtp_model_account_review import mask_identical_literal_lists

class LiteralListTest(unittest.TestCase):
 def test_only_exact_identifiers_masked(self):
  en='Plugins:\n  - calendar-file\n  - mail-to-task\n  - bogo-junk-pluginm'
  sv='Insticksprogram:\n  - calendar-file\n  - mail-to-task\n  - bogo-junk-pluginm'
  pair,identifiers=mask_identical_literal_lists((en,sv))
  self.assertEqual(len(identifiers),3)
  self.assertNotIn('bogo-junk-pluginm',pair[0])
  self.assertIn('bogo-junk-pluginm',identifiers.values())
  original=(en,sv.replace('pluginm','plugin'))
  self.assertEqual(mask_identical_literal_lists(original),(original,{}))
 def test_prose_not_masked(self):
  pair=('  - First feature here\n  - Another feature here',)*2
  self.assertEqual(mask_identical_literal_lists(pair),(pair,{}))
