import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_public_correction_queue as queue

class CorrectionQueueTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
        batch = self.root/'batch.json'
        batch.write_text(json.dumps([dict(package='example', description_id=123, source_sha256='source', candidate_short='Kort', candidate_long='Text')]))
        (self.root/'comparison.json').write_text('{}')
        (self.root/'observations.jsonl').write_text('{}\n')
        self.entry = dict(package='example', description_id=123, popcon_rank=10,
            batch=batch.name, comparison='comparison.json', observations='observations.jsonl',
            receipt='receipt.jsonl', batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest())
        self.queue = self.root/'queue.json'
        self.state = self.root/'state.json'
        self.queue.write_text(json.dumps([self.entry]))
        self.patch = patch.multiple(queue, ROOT=self.root, QUEUE=self.queue, STATE=self.state)
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def test_discovery_requires_bound_review_and_qa(self):
        from ddtp_queue_correct_worker import candidate_sha
        obs = self.root/'DDTP-advisory-next-public-observations-001.jsonl'
        obs.write_text('observations')
        observation_hash = hashlib.sha256(obs.read_bytes()).hexdigest()
        row = dict(package='another', description_id=456, source_sha256='src',
                   candidate_short='Kort', candidate_long='Text',
                   public_observation_sha256=observation_hash)
        batch = self.root/'DDTP-public-correction-456.json'
        batch.write_text(json.dumps([row]))
        digest = hashlib.sha256(batch.read_bytes()).hexdigest()
        comparison = self.root/'DDTP-public-correction-456-comparison.json'
        comparison.write_text(json.dumps(dict(input_sha256=digest, observation_sha256=observation_hash,
            rows=[dict(package='another', source_sha256='src', candidate_sha256=candidate_sha(row),
                       finding='semantically_equivalent')])))
        qa = self.root/'DDTP-public-correction-456-alla-granskningar.json'
        qa.write_text(json.dumps(dict(batch_sha256=digest, all_five_reports_current=1, lint_errors=0)))
        entries = []
        self.assertEqual(queue.discover_reviewed(entries), ['another'])
        self.assertEqual(entries[0]['batch_sha256'], digest)
        self.assertEqual(queue.discover_reviewed(entries), [])
        batch.write_text(json.dumps([dict(row, candidate_long='Ändrad')]))
        self.assertEqual(queue.discover_reviewed([]), [])

    def test_saved_receipt_prevents_replay(self):
        def save(*args):
            from ddtp_queue_correct_worker import candidate_sha
            row = json.loads((self.root/'batch.json').read_text())[0]
            (self.root/'receipt.jsonl').write_text(json.dumps(dict(status='saved_verified',
                package='example', description_id=123, source_sha256='source',
                candidate_sha256=candidate_sha(row)))+'\n')
        with patch.object(queue, 'submit_correction', side_effect=save) as submit:
            queue.main()
            queue.main()
            self.assertEqual(submit.call_count, 1)
        self.assertEqual(json.loads(self.state.read_text())[self.entry['batch_sha256']]['status'], 'saved_verified')

    def test_uncertain_write_is_held(self):
        def fail(*args):
            (self.root/'receipt.jsonl').write_text('{"status":"submit_started"}\n')
            raise RuntimeError('uncertain')
        with patch.object(queue, 'submit_correction', side_effect=fail) as submit:
            queue.main()
            queue.main()
            self.assertEqual(submit.call_count, 1)
        self.assertEqual(json.loads(self.state.read_text())[self.entry['batch_sha256']]['status'], 'held')

    def test_fetch_only_mismatch_recovers_at_most_once(self):
        from ddtp_queue_correct_worker import candidate_sha
        row = json.loads((self.root/'batch.json').read_text())[0]
        record = dict(package='example', description_id=123, source_sha256='source',
                      candidate_sha256=candidate_sha(row), status='force_fetch_started')
        (self.root/'receipt.jsonl').write_text(json.dumps(record)+'\n')
        self.state.write_text(json.dumps({self.entry['batch_sha256']: dict(status='held',
            error='Fetched form differs; reconcile before retrying')}))
        with patch.object(queue, 'submit_correction', side_effect=ValueError('still differs')) as submit:
            queue.main()
            queue.main()
            self.assertEqual(submit.call_count, 1)
            self.assertTrue(submit.call_args.kwargs['resume_fetched'])
        self.assertTrue(json.loads(self.state.read_text())[self.entry['batch_sha256']]['recovery_attempted'])

    def test_changed_batch_never_submits(self):
        (self.root/'batch.json').write_text('[]')
        with patch.object(queue, 'submit_correction') as submit:
            queue.main()
            submit.assert_not_called()

    def test_explicit_hold_withdraws_without_submission(self):
        holds = self.root/'DDTP-public-correction-holds'
        holds.mkdir()
        (holds/'123-reason.txt').write_text('Original is correct')
        with patch.object(queue, 'submit_correction') as submit:
            queue.main()
            submit.assert_not_called()
        self.assertEqual(json.loads(self.state.read_text())[self.entry['batch_sha256']]['status'], 'withdrawn')

    def test_dry_run_never_writes(self):
        with patch.object(queue, 'submit_correction') as submit:
            queue.main(dry_run=True)
            submit.assert_not_called()
        self.assertFalse(self.state.exists())

if __name__ == '__main__':
    unittest.main()
