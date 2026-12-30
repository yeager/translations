import unittest
from ddtp_terminal_public_readback import classify,parse_page
class ReadbackTests(unittest.TestCase):
 def setUp(self):
  self.row=dict(original_short='library',original_long=' source',
                candidate_short='bibliotek',candidate_long=' källa')
 def test_classification(self):
  source=('library',' source')
  self.assertEqual(classify(source,('bibliotek',' källa'),self.row),'verified')
  self.assertEqual(classify(source,('','parts-md5sum: abc not translated'),self.row),'partial_or_missing')
  self.assertEqual(classify(source,('bibliotek',' annan'),self.row),'different')
  self.assertEqual(classify(('other',' source'),None,self.row),'source_differs')
 def test_identity(self):
  page='<title>package: foo - desc_id: 12 - language: sv</title><pre>Source: foo\nDescription: library\nsource\n</pre><pre>Description-sv: bibliotek\nkälla\n</pre>'
  self.assertEqual(parse_page(page,'foo',12),(('library','source'),('bibliotek','källa')))
  with self.assertRaises(ValueError):parse_page(page,'bar',12)
if __name__=='__main__':unittest.main()
