import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import ddtp_semantic_hold as holds
from ddtp_queue_correct_worker import candidate_sha

class SemanticHoldTests(unittest.TestCase):
    def test_only_exact_revision_is_held(self):
        row = dict(package='example', source_sha256='source',
                   candidate_short='Kort', candidate_long='Text')
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'holds.json'
            path.write_text(json.dumps({'example': [dict(source_sha256='source',
                candidate_sha256=candidate_sha(row), reason='Incorrect meaning')]}))
            with patch.object(holds, 'PATH', path):
                holds._load.cache_clear()
                self.assertEqual(holds.semantic_hold(row), 'Incorrect meaning')
                self.assertIsNone(holds.semantic_hold(dict(row, candidate_long='Rätt text')))
                self.assertIsNone(holds.semantic_hold(dict(row, source_sha256='new')))
            holds._load.cache_clear()

if __name__ == '__main__':
    unittest.main()
