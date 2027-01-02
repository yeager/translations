import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, Mock

import ddtp_submit_public_correction_23470 as submit
from ddtp_queue_correct_worker import candidate_sha

class PublicCorrectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        for path in (submit.BATCH, submit.BATCH.with_name(submit.BATCH.stem+'-alla-granskningar.json'),
                     submit.ROOT/'DDTP-advisory-next-public-observations-003.jsonl'):
            shutil.copyfile(path, self.root/path.name)
        batch = self.root/submit.BATCH.name
        row, = json.loads(batch.read_text())
        self.evidence = self.root/'DDTP-public-correction-23470-comparison.json'
        self.evidence.write_text(json.dumps(dict(input_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(),
            rows=[dict(source_sha256=row['source_sha256'], candidate_sha256=candidate_sha(row),
                       finding='semantically_equivalent')])))
        self.batch = batch
        self.addCleanup(self.temp.cleanup)

    def test_pending_revision_prevents_write(self):
        client = Mock()
        client.is_logged_in.return_value = True
        client._request.return_value = (200, 'Pending review Pending translation forreview/libcairomm-1.0-1v5?23470')
        with patch.multiple(submit, ROOT=self.root, BATCH=self.batch,
                            LOG=self.root/'submission.jsonl'), \
             patch.object(submit.dc, 'DDTSSClient', return_value=client), \
             patch.object(submit, 'public_exact', return_value=23470), \
             patch.object(submit, 'verify_current_signed_source'), \
             patch.object(submit.time, 'sleep'), patch.object(submit, 'paced_write') as write:
            submit.main()
            write.assert_not_called()

    def test_stale_evidence_prevents_login(self):
        self.evidence.write_text('{}')
        with patch.multiple(submit, ROOT=self.root, BATCH=self.batch,
                            LOG=self.root/'submission.jsonl'), \
             patch.object(submit.dc, 'DDTSSClient') as client:
            with self.assertRaises((ValueError, KeyError)):
                submit.main()
            client.assert_not_called()

if __name__ == '__main__':
    unittest.main()
