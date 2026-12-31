import io
import hashlib
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import ddtp_offline_live_lookup as live


def page(short):
    return ('This Description is in forky\n<pre>Source: example\nDescription: ' +
            short + '\n Text.\n</pre>').encode()


class LookupTest(unittest.TestCase):
    def test_resumes_without_repeating_historical_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp) / 'lookup.sqlite3'
            entry = dict(package='example', source_sha256='source',
                         original_short='Current', original_long=' Text.')
            calls = []
            def fetch(url, timeout):
                calls.append(url)
                if 'package=' in url:
                    return io.BytesIO(b'ddt.cgi?desc_id=1 ddt.cgi?desc_id=2 ddt.cgi?desc_id=3 ddt.cgi?desc_id=4')
                return io.BytesIO(page('Current' if url.endswith('4') else 'Old'))
            with patch.object(live.urllib.request, 'urlopen', side_effect=fetch), \
                 patch.object(live.time, 'sleep'):
                with self.assertRaises(live.LookupDeferred):
                    live.lookup(entry, max_ids=2, cache=cache)
                self.assertEqual(live.lookup(entry, max_ids=2, cache=cache), (4, False))
            self.assertEqual(len(calls), 5)
            self.assertEqual(len(set(calls)), 5)

    def test_other_revision_reuses_mismatching_pages(self):
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp) / 'lookup.sqlite3'
            entry = dict(package='example', source_sha256='first',
                         original_short='Current', original_long=' Text.')
            calls = []
            def fetch(url, timeout):
                calls.append(url)
                if 'package=' in url:
                    return io.BytesIO(b'ddt.cgi?desc_id=1 ddt.cgi?desc_id=2')
                return io.BytesIO(page('Current' if url.endswith('2') else 'Old'))
            with patch.object(live.urllib.request, 'urlopen', side_effect=fetch), \
                 patch.object(live.time, 'sleep'):
                self.assertEqual(live.lookup(entry, cache=cache), (2, False))
                second = dict(entry, source_sha256='second', original_short='Other')
                with self.assertRaises(live.DescriptionUnavailable):
                    live.lookup(second, cache=cache)
            self.assertEqual(sum('desc_id=' in url for url in calls), 2)

    def test_published_requires_exact_source(self):
        entry = dict(original_short='Current', original_long=' Text.')
        self.assertIsNone(live.parse_description(page('Old').decode(), entry))
        body = page('Current').decode() + 'This Description is translated to <a href="#">sv</a>'
        self.assertTrue(live.parse_description(body, entry))

    def test_existing_swedish_requires_exact_signed_candidate(self):
        entry = dict(original_short='Current', original_long=' Text.',
                     candidate_short='Aktuell', candidate_long=' Text.')
        entry['description_md5'] = hashlib.md5(b'Current\n Text.\n').hexdigest()
        from ddtp_verify_signed_publications import text_key
        with patch.object(live, 'signed_swedish', return_value={
                entry['description_md5']: {text_key('Annan', ' Text.')}}):
            self.assertEqual(live.existing_translation_status(entry), 'needs_check')
        with patch.object(live, 'signed_swedish', return_value={
                entry['description_md5']: {text_key('Aktuell', ' Text.')}}):
            self.assertEqual(live.existing_translation_status(entry), 'already_published')
        entry['description_md5'] = 'wrong'
        self.assertEqual(live.existing_translation_status(entry), 'needs_check')


if __name__ == '__main__':
    unittest.main()
