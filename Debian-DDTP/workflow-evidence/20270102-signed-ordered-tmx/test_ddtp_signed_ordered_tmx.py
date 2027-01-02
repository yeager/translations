import unittest
from ddtp_signed_ordered_tmx import collect
from ddtp_queue_correct_worker import sha, candidate_sha

class SignedOrderedTests(unittest.TestCase):
    def setUp(self):
        self.row=dict(package='example', original_short='example',
                      original_long=' first line\n second line',
                      candidate_short='exempel', candidate_long=' första raden\n andra raden')
        self.key=('example',sha(self.row['original_short'],self.row['original_long']),
                  candidate_sha(self.row))
        self.entry=dict(zip(('package','source_sha256','candidate_sha256'),self.key))
        self.completion=dict(release_sha256='release',complete=[self.entry])
        self.publication=dict(release_sha256='release',
            rows=[dict(self.entry,status='signed_exact',description_md5=['md5'])])
        self.pairs={'md5':dict(self.row,original_long=' first line second line')}
        self.saved={self.key:self.row}

    def run_collect(self):
        return collect(self.completion,self.publication,self.pairs,self.saved,'release')

    def test_normalized_line_wrapping_only(self):
        self.assertEqual(len(self.run_collect()),2)

    def test_changed_release_rejected(self):
        self.publication['release_sha256']='other'
        with self.assertRaises(ValueError): self.run_collect()

    def test_changed_signed_text_rejected(self):
        self.pairs['md5']['candidate_long']=' another meaning'
        with self.assertRaises(ValueError): self.run_collect()

    def test_changed_reviewed_text_rejected(self):
        self.saved[self.key]=dict(self.row,candidate_short='changed')
        with self.assertRaises(ValueError): self.run_collect()

    def test_no_signed_receipt_rejected(self):
        self.publication['rows'][0]['status']='signed_other_translation'
        with self.assertRaises(ValueError): self.run_collect()

if __name__=='__main__': unittest.main()
