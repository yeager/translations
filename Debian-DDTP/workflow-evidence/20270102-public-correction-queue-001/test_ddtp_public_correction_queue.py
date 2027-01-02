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

    def test_dry_run_never_writes(self):
        with patch.object(queue, 'submit_correction') as submit:
            queue.main(dry_run=True)
            submit.assert_not_called()
        self.assertFalse(self.state.exists())

if __name__ == '__main__':
    unittest.main()
