import unittest
from ddtp_chain_publication_reconciliation import reconcile

class ReconciliationTest(unittest.TestCase):
    def test_exact_revision_and_deduplication(self):
        signed={'rows':[
            dict(package='a',source_sha256='s',candidate_sha256='c',status='signed_exact'),
            dict(package='b',source_sha256='s',candidate_sha256='old',status='signed_no_swedish'),
            dict(package='c',source_sha256='s',candidate_sha256='c',status='signed_other_translation')]}
        audit={'verified_keys':[['a','s','c'],['a','s','c'],['b','s','new'],['c','s','c']]}
        result=reconcile(signed,audit)
        self.assertEqual(result['ordered_live_public_exact'],3)
        self.assertEqual(result['signed_exact_after_ordered_live'],1)
        self.assertEqual(result['signed_other_translation'],1)
        self.assertEqual(result['not_in_signed_audit'],1)

if __name__=='__main__':unittest.main()
