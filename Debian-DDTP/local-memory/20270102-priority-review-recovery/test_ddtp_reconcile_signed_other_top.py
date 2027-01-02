import unittest

from ddtp_reconcile_signed_other_top import classify


class ReconcileTests(unittest.TestCase):
    def setUp(self):
        self.older = dict(original_short='Source', original_long=' First.\n .\n Second.',
                          candidate_short='Older', candidate_long=' First.\n .\n Second.')
        self.signed = dict(candidate_short='Signed', candidate_long=' First.\n .\n Second.')

    def test_exact_alternatives_and_third_text(self):
        source = ('Source', ' First.\n .\n Second.')
        self.assertEqual(classify(source, ('Older', 'First.\n .\n Second.'),
                                  self.older, self.signed), 'older_chain_exact')
        self.assertEqual(classify(source, ('Signed', 'First.\n .\n Second.'),
                                  self.older, self.signed), 'public_matches_signed_text')
        self.assertEqual(classify(source, ('Third', ' First.\n .\n Second.'),
                                  self.older, self.signed), 'third_text')

    def test_source_change_and_missing_swedish_are_not_claimed_exact(self):
        self.assertEqual(classify(('Changed', ' First.'), ('Signed', ' First.'),
                                  self.older, self.signed), 'source_differs')
        self.assertEqual(classify(('Source', ' First.\n .\n Second.'), None,
                                  self.older, self.signed), 'missing_swedish')
        self.assertEqual(classify(('Source', ' First.\n .\n Second.'),
                                  ('', 'parts-md5sum: abc not translated'),
                                  self.older, self.signed), 'missing_swedish')


if __name__ == '__main__':
    unittest.main()
