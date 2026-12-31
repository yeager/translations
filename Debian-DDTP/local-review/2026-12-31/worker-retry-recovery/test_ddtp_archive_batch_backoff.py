import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import ddtp_archive_submit_worker as worker

class BatchBackoffTest(unittest.TestCase):
    def test_deferral_expires_and_changes_invalidate(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            batch = root / 'batch.json'
            batch.write_text('first')
            with patch.object(worker, 'RETRY_STATE', root / 'retry.json'):
                worker.defer_batch(batch, 'batch_no_progress')
                state = worker.retry_state()
                self.assertTrue(worker.cooling_down(batch, state, 0))
                self.assertFalse(worker.cooling_down(batch, state, state[batch.name]['until']))
                batch.write_text('second')
                self.assertFalse(worker.cooling_down(batch, state, 0))

if __name__ == '__main__':
    unittest.main()
