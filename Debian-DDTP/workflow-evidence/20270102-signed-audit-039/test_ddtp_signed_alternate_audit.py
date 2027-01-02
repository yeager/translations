import unittest
from ddtp_signed_alternate_audit import audit, evidence_status
from ddtp_queue_correct_worker import sha, candidate_sha


class SignedAlternateAuditTest(unittest.TestCase):
    def test_latest_model_result_and_manual_provenance(self):
        key = ('source', 'candidate')
        model = {key: [dict(status='equivalent', timestamp=1),
                       dict(status='needs_check', timestamp=2)]}
        self.assertEqual(evidence_status(*key, set(), model), 'needs_check')
        self.assertEqual(evidence_status(*key, {key}, model), 'assistant_compared')
        self.assertEqual(evidence_status('other', 'candidate', {key}, model), 'unreviewed')

    def test_different_signed_text_never_counts_as_exact(self):
        live = dict(original_short='library', original_long=' A library.',
                    candidate_short='bibliotek', candidate_long=' Ett bibliotek.')
        signed = dict(live, candidate_short='ett bibliotek')
        signed['source_sha256'] = sha(signed['original_short'], signed['original_long'])
        key = ('example', 'source', 'candidate')
        report = dict(rows=[dict(package=key[0], source_sha256=key[1],
            candidate_sha256=key[2], description_md5=['md5'], status='signed_other_translation')])
        result = audit(report, {key}, {key: live}, {'md5': signed}, set(), {})
        self.assertEqual(result[0]['status'], 'different_signed_text')
        self.assertFalse(result[0]['exact_publication'])
        signed['original_short'] = 'another source'
        result = audit(report, {key}, {key: live}, {'md5': signed}, set(), {})
        self.assertEqual(result[0]['status'], 'source_or_text_unverified')


if __name__ == '__main__':
    unittest.main()
