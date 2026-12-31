import hashlib
import unittest
from ddtp_reconcile_existing_live import classify
from ddtp_verify_signed_publications import text_key

class ExistingLiveTests(unittest.TestCase):
    def setUp(self):
        self.md5=hashlib.md5(b'Short\n Long\n').hexdigest()
        self.item=dict(source_sha256='source',description_md5=self.md5,
                       original_short='Short',original_long=' Long')
        self.audit=dict(source_sha256='source',original_short='Short',original_long=' Long',
                        live_short='Kort',live_long=' Lång')

    def test_exact_signed(self):
        self.assertEqual(classify(self.item,self.audit,{self.md5:{text_key('Kort',' Lång')}}),
                         'signed_present')

    def test_unsigned_and_different(self):
        self.assertEqual(classify(self.item,self.audit,{}),'existing_live_reviewed')
        self.assertEqual(classify(self.item,self.audit,{self.md5:{text_key('Annan',' Text')}}),
                         'needs_check')

    def test_changed_source(self):
        self.assertIsNone(classify(dict(self.item,original_long=' Different'),self.audit,{}))
        self.assertIsNone(classify(dict(self.item,source_sha256='other'),self.audit,{}))

if __name__=='__main__':unittest.main()
