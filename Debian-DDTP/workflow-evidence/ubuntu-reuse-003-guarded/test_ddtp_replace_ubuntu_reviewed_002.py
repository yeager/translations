import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import ddtp_replace_ubuntu_reviewed_002 as replacement


class ReplacementTest(unittest.TestCase):
    def test_exact_reviewed_checkpoint(self):
        rows=list(replacement.verified_rows())
        self.assertEqual(len(rows),4)
        self.assertTrue(all(replacement.candidate_sha(a)!=replacement.candidate_sha(b)
                            for a,b in rows))

    def test_stale_qa_cannot_replace(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'qa.json'
            path.write_text('{}')
            with patch.object(replacement,'QA',path), self.assertRaises((ValueError,KeyError)):
                list(replacement.verified_rows())

    def test_rejects_unscoped_paths(self):
        with self.assertRaises(ValueError):
            replacement.configure('../other',Path('/tmp/review.json'))


if __name__=='__main__':unittest.main()
