import json
import tempfile
import unittest
from pathlib import Path
from ddtp_offline_draft_producer import pending, batch_number, REVISION, digest


class ProducerTest(unittest.TestCase):
    def test_batch_number_requires_exact_filename(self):
        self.assertIsNone(batch_number(Path('draft.json')))
        self.assertIsNone(batch_number(Path('DDTP-debian-fallback-abc-utkast.json')))
        self.assertEqual(batch_number(Path('DDTP-debian-fallback-081-utkast.json')), 81)

    def test_only_exact_revision_is_complete(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            draft, reference = root / 'draft.json', root / 'ref.jsonl'
            row = dict(package='example', original_short='Short', original_paragraphs=['Long'])
            draft.write_text(json.dumps([row]))
            self.assertTrue(pending(draft, reference))
            ref = dict(package='example', input_sha256=digest(['Short', 'Long']), model_revision=REVISION)
            reference.write_text(json.dumps(ref) + '\n')
            self.assertFalse(pending(draft, reference))
            row['original_paragraphs'] = ['Changed']
            draft.write_text(json.dumps([row]))
            self.assertTrue(pending(draft, reference))


if __name__ == '__main__':
    unittest.main()
