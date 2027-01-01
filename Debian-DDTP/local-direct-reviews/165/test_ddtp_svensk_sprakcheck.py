import datetime
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_svensk_sprakcheck as qa


class LanguageCacheTests(unittest.TestCase):
    def test_sibling_cache_requires_exact_identity_and_current_tools(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            batch = directory / 'DDTP-advisory-test-111111111111.json'
            sibling = directory / 'DDTP-advisory-test-222222222222.sprakcheck.jsonl'
            now = datetime.datetime.now(datetime.timezone.utc).isoformat()
            row = dict(package='example', source_sha256='source',
                       candidate_sha256='candidate', checked_at_utc=now,
                       svlang={}, hunspell_unknown=[])
            sibling.write_text(json.dumps(row) + '\n' + '{partial\n')
            key = ('example', 'source', 'candidate')
            wrong = ('example', 'changed', 'candidate')
            with patch.object(qa, 'resource_mtime', return_value=0):
                cached = {}
                qa.sibling_cache(batch, [key, wrong], cached)
                self.assertEqual(set(cached), {key})
            future = datetime.datetime.now().timestamp() + 3600
            with patch.object(qa, 'resource_mtime', return_value=future):
                cached = {}
                qa.sibling_cache(batch, [key], cached)
                self.assertFalse(cached)

    def test_failed_checks_are_not_reused(self):
        self.assertFalse(qa.usable({'tool_error': 'TimeoutExpired',
                                    'svlang': {}, 'hunspell_unknown': []}))

    @unittest.skipUnless(shutil.which('hunspell') and qa.DICT.with_suffix('.dic').exists(),
                         'hunspell-sv unavailable')
    def test_batched_hunspell_matches_individual_checks(self):
        entries = [dict(candidate_short='En svensk beskrivning',
                        candidate_long='Ett paket med filer.'),
                   dict(candidate_short='Test av zzzqxyz',
                        candidate_long='Stöd för programbibliotek.')]
        self.assertEqual(qa.hunspell_batch(entries),
                         [qa.hunspell(e['candidate_short'] + '\n' + e['candidate_long'])
                          for e in entries])


if __name__ == '__main__':
    unittest.main()
