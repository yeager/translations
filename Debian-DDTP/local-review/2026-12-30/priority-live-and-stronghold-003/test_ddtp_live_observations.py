import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from ddtp_live_observations import observed_revisions
from ddtp_queue_correct_worker import sha, candidate_sha

class ObservationsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.old = dict(package='example', original_short='Library', original_long=' A library.',
                        candidate_short='Bibliotek', candidate_long=' Ett bibliotek.',
                        source_sha256=sha('Library', ' A library.'))
        self.new = dict(self.old, candidate_short='Ett bibliotek')
        stem = 'DDTP-header-live-reconciled-002'
        raw = json.dumps([self.new]).encode()
        (self.root/(stem+'.json')).write_bytes(raw)
        self.report = dict(batch_sha256=hashlib.sha256(raw).hexdigest(),
            rows=[dict(package='example', source_sha256=self.old['source_sha256'],
                       candidate_sha256=candidate_sha(self.new),
                       all_five_reports_current=True, lint_errors=[])])
        self.proof = dict(package='example', method='read_only_live_owner_page',
            owner_observed='yeager', publication_verified=False, submitted_by_this_check=False, checked_at=100,
            source_sha256=self.old['source_sha256'], previous_local_sha256=candidate_sha(self.old),
            candidate_sha256=candidate_sha(self.new))
        self.report_path = self.root/(stem+'-alla-granskningar.json')
        self.proof_path = self.root/(stem+'-evidence.json')
        self.report_path.write_text(json.dumps(self.report))
        self.proof_path.write_text(json.dumps([self.proof]))

    def test_exact_fresh_observation(self):
        result = observed_revisions(self.root, {'example': self.old}, now=101)
        self.assertEqual(result['example'][0], self.new)
        self.assertFalse(result['example'][1]['submitted_by_this_check'])

    def test_expired_or_changed_previous(self):
        self.assertFalse(observed_revisions(self.root, {'example': self.old}, now=86500))
        self.assertFalse(observed_revisions(self.root, {'example': self.new}, now=101))

    def test_public_observation_requires_source_verification(self):
        self.proof.update(method='read_only_public_page', publication_verified=True,
                          description_id=123, source_current_verified=True)
        self.proof_path.write_text(json.dumps([self.proof]))
        self.assertIn('example', observed_revisions(self.root, {'example': self.old}, now=101))
        self.proof['source_current_verified'] = False
        self.proof_path.write_text(json.dumps([self.proof]))
        self.assertFalse(observed_revisions(self.root, {'example': self.old}, now=101))

    def test_mismatched_report(self):
        self.report['batch_sha256'] = 'wrong'
        self.report_path.write_text(json.dumps(self.report))
        self.assertFalse(observed_revisions(self.root, {'example': self.old}, now=101))

if __name__ == '__main__':
    unittest.main()
