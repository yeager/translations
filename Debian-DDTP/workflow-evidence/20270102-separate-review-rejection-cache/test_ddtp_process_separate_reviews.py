import unittest
from ddtp_process_separate_reviews import eligible_batch_name


class DiscoveryTests(unittest.TestCase):
    def test_only_new_named_batches(self):
        self.assertTrue(eligible_batch_name("DDTP-parent-reviewed-420.json"))
        self.assertTrue(eligible_batch_name("DDTP-parent-reviewed-999.json"))
        self.assertTrue(eligible_batch_name("DDTP-parent-reviewed-1000.json"))
        for name in ("DDTP-parent-reviewed-419.json", "../DDTP-parent-reviewed-420.json",
                     "DDTP-parent-reviewed-420-alla-granskningar.json", ""):
            self.assertFalse(eligible_batch_name(name))

class RejectionTests(unittest.TestCase):
    def test_only_definitive_mismatch_is_cached(self):
        from subprocess import CompletedProcess
        from ddtp_process_separate_reviews import definitive_mismatch
        self.assertTrue(definitive_mismatch(CompletedProcess([], 1, stderr="ValueError: Evidence mismatch: example")))
        self.assertFalse(definitive_mismatch(CompletedProcess([], 1, stderr="network timeout")))
        self.assertFalse(definitive_mismatch(CompletedProcess([], 0, stderr="ValueError: Evidence mismatch: example")))

    def test_fingerprint_changes_with_release_and_evidence(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from ddtp_process_separate_reviews import rejection_fingerprint
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            batch=root/'batch.json'; review=root/'review.json'; release=root/'InRelease'
            qa=root/'batch-alla-granskningar.json'
            for path in (batch, review, release, qa): path.write_text('original')
            original=rejection_fingerprint(batch, review, release)
            for path in (batch, review, release, qa):
                path.write_text('changed')
                self.assertNotEqual(original,rejection_fingerprint(batch,review,release))
                path.write_text('original')

if __name__ == "__main__":
    unittest.main()
