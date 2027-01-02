import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from xml.etree.ElementTree import ParseError

from ddtp_terminology_qa import read_ddtp_snapshot


class SnapshotTests(unittest.TestCase):
    def test_complete_snapshot_and_invalid_document(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'sv-ddtp.tmx'
            lock = Path(directory) / 'sync.lock'
            data = b'<tmx><body><tu /></body></tmx>'
            path.write_bytes(data)
            self.assertEqual(read_ddtp_snapshot(path, lock), data)
            path.write_bytes(b'<tmx><body>')
            with patch('ddtp_terminology_qa.time.sleep') as sleep:
                with self.assertRaises(ParseError):
                    read_ddtp_snapshot(path, lock)
                self.assertEqual(sleep.call_count, 2)

    def test_retry_after_partial_write(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'sv-ddtp.tmx'
            path.write_bytes(b'<tmx>')
            data = b'<tmx><body /></tmx>'
            with patch('ddtp_terminology_qa.time.sleep', side_effect=lambda _: path.write_bytes(data)):
                self.assertEqual(read_ddtp_snapshot(path), data)


if __name__ == '__main__':
    unittest.main()
