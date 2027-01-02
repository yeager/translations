import json
import tempfile
import unittest
from pathlib import Path

from ddtp_local_translate import split_for_tokens, digest, REVISION
from ddtp_offline_draft_producer import pending


class TokenSplittingTest(unittest.TestCase):
    def test_preserves_words_and_limit(self):
        source = 'One two three. Four five six seven eight nine.'
        count = lambda s: len(s.split()) + 2
        chunks = split_for_tokens(source, count, 6)
        self.assertEqual(' '.join(chunks), source)
        self.assertTrue(all(count(c) <= 6 for c in chunks))

    def test_unsplittable_group_is_held(self):
        with self.assertRaises(ValueError):
            split_for_tokens('word', lambda s: 100, 10)

    def test_all_numbered_batches_retry_token_limit_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row = dict(package='example', original_short='Short', original_paragraphs=['Long'])
            ref = root / 'ref.jsonl'
            record = dict(package='example', input_sha256=digest(['Short', 'Long']),
                          model_revision=REVISION, status='needs_check', reason='input exceeds 384 tokens')
            ref.write_text(json.dumps(record)+'\n')
            for number, expected in [('001', True), ('080', True), ('081', True)]:
                batch = root / f'DDTP-debian-fallback-{number}-utkast.json'
                batch.write_text(json.dumps([row]))
                self.assertEqual(pending(batch, ref), expected)
            with ref.open('a') as f:
                f.write(json.dumps(dict(record, status='draft'))+'\n')
            self.assertFalse(pending(batch, ref))


if __name__ == '__main__':
    unittest.main()
