import hashlib
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import ddtp_refresh_debian_index as refresh


class BinaryIndexTests(unittest.TestCase):
    def test_fetch_before_release_and_reuse(self):
        data = b'index fixture'
        digest = hashlib.sha256(data).hexdigest()
        hashes = {'main/binary-amd64/Packages.xz': digest,
                  'main/i18n/Translation-en.xz': 'ignored'}
        with tempfile.TemporaryDirectory() as tmp, patch.object(refresh, 'INDEX', Path(tmp)), \
                patch.object(refresh, 'fetch', return_value=data) as fetch:
            refresh.ensure_binary_indexes(hashes)
            refresh.ensure_binary_indexes(hashes)
            self.assertEqual(fetch.call_count, 1)
            self.assertEqual((Path(tmp) / f'Packages-{digest}.xz').read_bytes(), data)

    def test_invalid_download_not_published(self):
        digest = '0' * 64
        with tempfile.TemporaryDirectory() as tmp, patch.object(refresh, 'INDEX', Path(tmp)), \
                patch.object(refresh, 'fetch', return_value=b'wrong'):
            with self.assertRaises(ValueError):
                refresh.ensure_binary_indexes({'contrib/binary-all/Packages.xz': digest})
            self.assertEqual(list(Path(tmp).iterdir()), [])


if __name__ == '__main__':
    unittest.main()
