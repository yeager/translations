import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import ddtp_postsave_malin_compare as worker
from ddtp_queue_correct_worker import sha,candidate_sha

class SavedCorrectionTests(unittest.TestCase):
    def test_transient_model_failure_retries_without_six_hour_delay(self):
        self.assertEqual(worker.retry_delay(dict(status='read_or_model_error',
                         error='incomplete model response')), 120)
        self.assertEqual(worker.retry_delay(dict(status='read_or_model_error',
                         error='unexpected source mismatch')), 21600)

    def test_only_hash_bound_saved_owner_corrections_are_selected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            row=dict(package='example',original_short='image library',
                     original_long=' A library for reading images.',candidate_short='bildbibliotek',
                     candidate_long=' Ett bibliotek för att läsa bilder.')
            row['source_sha256']=sha(row['original_short'],row['original_long'])
            batch=root/'DDTP-example-correction-001.json'
            batch.write_text(json.dumps([row]))
            check=dict(package='example',source_sha256=row['source_sha256'],
                       candidate_sha256=candidate_sha(row),all_five_reports_current=True,lint_errors=[])
            report=dict(batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(),rows=[check])
            batch.with_name(batch.stem+'-alla-granskningar.json').write_text(json.dumps(report))
            receipt=dict(package='example',source_sha256=row['source_sha256'],
                candidate_sha256=candidate_sha(row),status='saved',owner_after='yeager',
                description_id=123,timestamp=100)
            batch.with_name(batch.stem+'.corrections.jsonl').write_text(json.dumps(receipt)+'\n')
            with patch.object(worker,'ROOT',root),patch.object(worker,'LOG',root/'log.jsonl'), \
                 patch.object(worker,'submitted_batch_index',return_value=({},{})), \
                 patch.object(worker,'blocked_revisions',return_value=set()):
                self.assertEqual(len(worker.candidates()),1)
                batch.write_text(json.dumps([dict(row,candidate_long=' changed')]))
                self.assertEqual(worker.candidates(),[])

if __name__=='__main__':unittest.main()
