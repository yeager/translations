import json
import tempfile
import unittest
from pathlib import Path
from ddtp_existing_queue_producer import write_new


class AtomicEvidenceTests(unittest.TestCase):
    def test_complete_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/'audit.json'
            write_new(p, [{'package': 'example'}])
            self.assertEqual(json.loads(p.read_text()), [{'package': 'example'}])
            with self.assertRaises(FileExistsError):
                write_new(p, [])
            self.assertEqual(json.loads(p.read_text()), [{'package': 'example'}])
            self.assertEqual(list(Path(tmp).iterdir()), [p])


if __name__ == '__main__':
    unittest.main()
