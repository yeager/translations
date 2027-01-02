import tempfile
import unittest
from pathlib import Path

import ddtp_discover_ubuntu_reviewed as discovery
import ddtp_replace_ubuntu_reviewed_002 as replacement


class DiscoveryTest(unittest.TestCase):
    def test_only_complete_named_checkpoints_are_discovered(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            (root/'malin-independent-ubuntu-reuse-002-corrected-010-019.json').write_text('{}')
            (root/'malin-independent-ubuntu-reuse-002-corrected-../../x.json'.replace('/','_')).write_text('{}')
            self.assertEqual(list(discovery.discover(root)),[])
            stem=discovery.PREFIX+'010-019'
            for suffix in ('.json','-manifest.json','-author.json','-alla-granskningar.json'):
                (root/(stem+suffix)).write_text('{}')
            found=list(discovery.discover(root))
            self.assertEqual(len(found),1)
            self.assertEqual(found[0][0],stem)

    def test_fingerprint_changes_with_proof(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            for name in ('DDTP-ubuntu-reuse-local-audit-002.json',
                         'DDTP-ubuntu-reuse-local-audit-002-alla-granskningar.json','batch','review'):
                (root/name).write_text('old')
            review=root/'review';files=[root/'batch']
            before=discovery.fingerprint(root,review,files)
            review.write_text('new')
            self.assertNotEqual(before,discovery.fingerprint(root,review,files))

    def test_original_first_checkpoint_uses_first10_author(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            review=root/'malin-independent-ubuntu-reuse-002-original-000-009.json'
            review.write_text('{}')
            self.assertEqual(list(discovery.discover_originals(root)),[])
            author=root/'DDTP-ubuntu-reuse-local-audit-002-author-triage-first10.json'
            author.write_text('{}')
            found=list(discovery.discover_originals(root))
            self.assertEqual(found,[('original-000-009',review,[author])])

    def test_batch_003_is_scoped_separately(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            review=root/'malin-independent-ubuntu-reuse-003-original-000-009.json'
            author=root/'DDTP-ubuntu-reuse-local-audit-003-author-triage-000-009.json'
            review.write_text('{}');author.write_text('{}')
            self.assertEqual(list(discovery.discover_originals(root,'002')),[])
            self.assertEqual(list(discovery.discover_originals(root,'003')),
                             [('original-003-000-009',review,[author])])

    def test_resume_preserves_advanced_correction(self):
        self.assertEqual(replacement.classify_existing([('old','needs_check'),('new','staged')],
                                                       'old','new'),'existing')
        self.assertEqual(replacement.classify_existing([('old','needs_check')],'old','new'),'new')
        with self.assertRaises(ValueError):
            replacement.classify_existing([('old','staged')],'old','new')
        with self.assertRaises(ValueError):
            replacement.classify_existing([('other','model_pending')],'old','new')


if __name__=='__main__':unittest.main()
