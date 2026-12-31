import unittest
from ddtp_submit_signed_corrections import pending_matches

class PendingMatchTests(unittest.TestCase):
    def setUp(self):
        self.row=dict(package='example',original_short='Short',original_long='Long text',
                      candidate_short='Kort',candidate_long='Lång text')
        self.page=dict(package='example',short_orig='Short',long_orig='Long text',
                       short_trans='Kort',long_trans='Lång text')

    def test_exact(self):
        self.assertTrue(pending_matches(self.page,self.row))

    def test_changed_source_or_translation(self):
        for key in ('package','short_orig','long_orig','short_trans','long_trans'):
            with self.subTest(key=key):
                self.assertFalse(pending_matches(dict(self.page,**{key:'Different'}),self.row))

if __name__=='__main__':unittest.main()
