import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_alla_granskningar import ddtp_memory_current


class SignedMemoryFreshnessTests(unittest.TestCase):
    def test_requires_matching_signed_memory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            memory = root / 'sv-ddtp.tmx'
            memory.write_text('reviewed')
            report = root / 'batch-terminologi.jsonl'
            manifest = report.with_suffix('.sources.json')
            with patch('ddtp_terminology_qa.DDTP_TM_ROOT', root):
                self.assertFalse(ddtp_memory_current(report))
                manifest.write_text(json.dumps({'resources': [{
                    'file': str(memory),
                    'sha256': hashlib.sha256(memory.read_bytes()).hexdigest(),
                }]}))
                self.assertTrue(ddtp_memory_current(report))
                memory.write_text('new revision')
                self.assertFalse(ddtp_memory_current(report))
