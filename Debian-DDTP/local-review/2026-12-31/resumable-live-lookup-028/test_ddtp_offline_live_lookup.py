import io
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

    def test_published_requires_exact_source(self):
        entry = dict(original_short='Current', original_long=' Text.')
        self.assertIsNone(live.parse_description(page('Old').decode(), entry))
        body = page('Current').decode() + 'This Description is translated to <a href="#">sv</a>'
        self.assertTrue(live.parse_description(body, entry))


if __name__ == '__main__':
    unittest.main()
