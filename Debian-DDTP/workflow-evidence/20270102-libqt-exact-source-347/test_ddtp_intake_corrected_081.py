import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from ddtp_intake_corrected_081 import eligible, digest
from ddtp_queue_correct_worker import sha, candidate_sha

class CorrectedIntakeTest(unittest.TestCase):
    def fixture(self, root, warning=False):
        row=dict(package='example', original_short='A library',
                 original_long=' A library for text processing.',
                 candidate_short='Ett bibliotek', candidate_long=' Ett bibliotek för textbehandling.')
        row['source_sha256']=sha(row['original_short'],row['original_long'])
        row['candidate_sha256']=candidate_sha(row)
        batch,qa,review=(root / n for n in ('batch.json','qa.json','review.json'))
        batch.write_text(json.dumps([row]))
        hashes={k:row[k] for k in ('package','source_sha256','candidate_sha256')}
        qa.write_text(json.dumps(dict(batch_sha256=digest(batch),rows=[
            dict(hashes,all_five_reports_current=True,lint_errors=[],lint_warnings=['warning'] if warning else [])])))
        review.write_text(json.dumps(dict(batch_sha256=digest(batch),qa_sha256=digest(qa),
            signed_source_verified=True,rows=[dict(hashes,finding='semantically_equivalent')])))
        return batch,qa,review
    @patch('ddtp_intake_corrected_081.source_held', return_value=False)
    def test_exact_clean_only(self, held):
        with tempfile.TemporaryDirectory() as d:
            paths=self.fixture(Path(d))
            self.assertEqual(len(list(eligible(*paths))),1)
            paths[1].write_text(paths[1].read_text()+' ')
            with self.assertRaises(ValueError):
                list(eligible(*paths))
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(list(eligible(*self.fixture(Path(d),warning=True))),[])

if __name__ == '__main__':
    unittest.main()
