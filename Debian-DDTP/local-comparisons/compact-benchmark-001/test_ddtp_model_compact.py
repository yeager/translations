import unittest
from ddtp_model_account_review import decode_compact

class CompactTests(unittest.TestCase):
    def test_decodes_all_segments_to_existing_schema(self):
        self.assertEqual(decode_compact({'s':[{'i':0,'v':'E','r':'Package purpose matches'},
            {'i':1,'v':'I','r':'Missing daemon requirement'}]},2),
            [{'index':0,'verdict':'equivalent','reason':'Package purpose matches'},
             {'index':1,'verdict':'incorrect','reason':'Missing daemon requirement'}])

    def test_rejects_missing_duplicate_and_empty_reasons(self):
        for data in ({'s':[]},{'s':[{'i':1,'v':'E','r':'Checked'}]},
                     {'s':[{'i':0,'v':'E','r':'  '}]},
                     {'s':[{'i':0,'v':'E','r':'Correct translation with equivalent meaning'}]},
                     {'s':[{'i':0,'v':'E','r':'Checked','extra':1}]}):
            with self.subTest(data=data), self.assertRaises(ValueError):
                decode_compact(data,1)

if __name__=='__main__': unittest.main()
