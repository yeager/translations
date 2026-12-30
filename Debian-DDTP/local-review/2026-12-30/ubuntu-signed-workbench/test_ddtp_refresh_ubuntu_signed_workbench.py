import unittest
from ddtp_refresh_ubuntu_signed_workbench import join
from ddtp_queue_correct_worker import sha


class UbuntuWorkbenchTest(unittest.TestCase):
    def setUp(self):
        self.source = dict(package='example', description_md5='abc', description_id=12,
                           original_short='A simple editor', original_long=' An editor for text.',
                           status='language_review')
        self.source['source_sha256'] = sha(self.source['original_short'], self.source['original_long'])
        self.candidate = dict(self.source, popcon_rank=1, candidate_short='En enkel redigerare',
                              candidate_paragraphs=['En redigerare för text.'],
                              ubuntu_sources=['ubuntu-sv.po'])
        self.live = {('example', 'abc'): self.source}

    def test_exact_source_is_advisory_only(self):
        row, = join([self.candidate], self.live, set(), {})
        self.assertTrue(row['advisory_only'])
        self.assertFalse(row['language_checked'])
        self.assertFalse(row['ubuntu_upstream_reviewed'])
        self.assertEqual(row['source_sha256'], self.source['source_sha256'])

    def test_changed_source_and_missing_provenance_are_excluded(self):
        self.candidate['original_long'] = ' A different description.'
        self.assertEqual(join([self.candidate], self.live, set(), {}), [])
        self.candidate['original_long'] = self.source['original_long']
        self.candidate['ubuntu_sources'] = []
        self.assertEqual(join([self.candidate], self.live, set(), {}), [])

    def test_staged_and_held_sources_are_excluded(self):
        self.assertEqual(join([self.candidate], self.live, {'example'}, {}), [])
        holds = {'example': {'source_sha256': self.source['source_sha256']}}
        self.assertEqual(join([self.candidate], self.live, set(), holds), [])

    def test_published_and_invalid_hash_are_excluded(self):
        self.source['status'] = 'published'
        self.assertEqual(join([self.candidate], self.live, set(), {}), [])
        self.source.update(status='language_review', source_sha256='wrong')
        self.assertEqual(join([self.candidate], self.live, set(), {}), [])


if __name__ == '__main__':
    unittest.main()
