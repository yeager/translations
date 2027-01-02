import json
from pathlib import Path
import shutil
import tempfile
import unittest

from ddtp_promote_signed_staging import ROOT, current_revision, promote


class PromoteSignedStagingTests(unittest.TestCase):
    def test_versioned_author_report_is_bound_to_current_qa(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stage = root / 'staged-582'
            shutil.copytree(ROOT / '.ddtp-signed-qa/staged-582', stage)
            self.assertTrue(promote(stage, root, current_revision()))
            self.assertTrue((root / 'malin-author-comparison-582-v2.json').exists())
            self.assertFalse((root / 'malin-author-comparison-582.json').exists())

    def test_second_malin_authored_batch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stage = root / 'staged-581'
            shutil.copytree(ROOT / '.ddtp-signed-qa/staged-581', stage)
            self.assertTrue(promote(stage, root, current_revision()))
            proof = json.loads((root / 'offline-review-signed-581.json').read_text())
            self.assertEqual(proof['reviewer'], 'separate-agent-offline-review-role')
            self.assertTrue((root / 'malin-author-comparison-581.json').exists())

    def test_malin_authored_580_keeps_distinct_local_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stage = root / 'staged-580'
            shutil.copytree(ROOT / '.ddtp-signed-qa/staged-580', stage)
            self.assertTrue(promote(stage, root, current_revision()))
            proof = json.loads((root / 'offline-review-signed-580.json').read_text())
            author = json.loads((root / 'malin-author-comparison-580.json').read_text())
            self.assertEqual(proof['reviewer'], 'separate-agent-offline-review-role')
            self.assertEqual(author['reviewer'], 'author-malin-role')
            self.assertFalse((root / 'malin-independent-signed-580.json').exists())

    def test_580_cannot_substitute_author_for_independent_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stage = root / 'staged-580'
            shutil.copytree(ROOT / '.ddtp-signed-qa/staged-580', stage)
            proof = stage / 'offline-review-signed-580.json'
            data = json.loads(proof.read_text())
            data['reviewer'] = 'author-malin-role'
            proof.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                promote(stage, root, current_revision())
            self.assertFalse((root / 'DDTP-signed-qa-fixes-580.json').exists())

    def test_exact_promotion_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            stage=root/'staged-571'
            shutil.copytree(ROOT/'.ddtp-signed-qa/staged-571',stage)
            rev=current_revision()
            self.assertTrue(promote(stage,root,rev))
            batch=root/'DDTP-signed-qa-fixes-571.json'
            original=batch.read_bytes()
            self.assertFalse(promote(stage,root,rev))
            self.assertEqual(batch.read_bytes(),original)

    def test_stale_revision_and_changed_review_are_held(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            stage=root/'staged-571'
            shutil.copytree(ROOT/'.ddtp-signed-qa/staged-571',stage)
            with self.assertRaises(ValueError):
                promote(stage,root,'stale')
            proof=stage/'malin-independent-signed-571.json'
            d=json.loads(proof.read_text())
            d['rows'][0]['candidate_sha256']='bad'
            proof.write_text(json.dumps(d))
            with self.assertRaises(ValueError):
                promote(stage,root,current_revision())
            self.assertFalse((root/'DDTP-signed-qa-fixes-571.json').exists())


if __name__=='__main__': unittest.main()
