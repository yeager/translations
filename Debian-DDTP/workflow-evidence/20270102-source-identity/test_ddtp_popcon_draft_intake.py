import hashlib
import unittest
from ddtp_popcon_draft_intake import join

class IntakeTests(unittest.TestCase):
    def setUp(self):
        self.md5=hashlib.md5(b'Short\n Long text.\n').hexdigest()
        self.source=(self.md5,'example',['Description-en: Short',' Long text.'])
        self.draft=dict(package='example',description_md5=self.md5,original_short='Short',
                        original_paragraphs=['Long text.'],candidate_short='Kort',
                        candidate_paragraphs=['Lång text.'],language_checked=True)
    def test_exact_is_unreviewed(self):
        row=join(self.draft,self.source,42)
        self.assertEqual(row['popcon_rank'],42)
        self.assertFalse(row['language_checked'])
        self.assertFalse(row['second_pass_checked'])
    def test_changed_source_rejected(self):
        for key,value in [('original_short','Changed'),('original_paragraphs',['Changed']),
                          ('description_md5','bad'),('package','other')]:
            self.assertIsNone(join(dict(self.draft,**{key:value}),self.source,42))
    def test_missing_translation_rejected(self):
        self.assertIsNone(join(dict(self.draft,candidate_paragraphs=[]),self.source,42))

if __name__=='__main__':unittest.main()
