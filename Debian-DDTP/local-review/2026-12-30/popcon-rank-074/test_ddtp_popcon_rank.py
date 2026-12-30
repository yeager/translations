import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_popcon_rank as ranks
from ddtp_submit_yeager_reviewed_archive import priority_window


class PopconRankTests(unittest.TestCase):
    def test_current_rank_overrides_missing_or_stale_embedded_rank(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'ranks.tsv'
            path.write_text('paket\tpopcon_rank\nexample\t12\n')
            with patch.object(ranks, 'RANKS', path):
                self.assertEqual(ranks.package_rank(dict(package='example')), 12)
                self.assertEqual(ranks.package_rank(dict(package='example', popcon_rank=99)), 12)
                self.assertEqual(ranks.package_rank(dict(package='other', popcon_rank=30)), 30)

    def test_unknown_rank_is_last(self):
        with patch.object(ranks, 'RANKS', Path('/nonexistent/ddtp-ranks.tsv')):
            self.assertEqual(ranks.package_rank(dict(package='other')), ranks.UNKNOWN)

    def test_priority_window_uses_current_ranks(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'ranks.tsv'
            path.write_text('paket\tpopcon_rank\nfirst\t2\nsecond\t10\n')
            rows = [dict(package='second'), dict(package='first')]
            with patch.object(ranks, 'RANKS', path):
                self.assertEqual(priority_window(rows, set(), 2, [5]), [rows[1]])


if __name__ == '__main__':
    unittest.main()
