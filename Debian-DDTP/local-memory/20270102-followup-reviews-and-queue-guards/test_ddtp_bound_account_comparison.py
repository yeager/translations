import json
import tempfile
import unittest
from pathlib import Path

from ddtp_bound_account_comparison import signed_review_pass
from ddtp_queue_correct_worker import candidate_sha


class BoundComparisonTests(unittest.TestCase):
    def test_requires_matching_equivalent_malin_proof(self):
        row = dict(package='example', source_sha256='source', signed_previous_sha256='old',
                   candidate_short='Exempel', candidate_long=' Beskrivning.')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proof = dict(reviewer='separate-agent-malin-role', scope='local only; no DDTSS action',
                         signed_source_verified=True, rows=[dict(package='example',
                         source_sha256='source', candidate_sha256=candidate_sha(row),
                         verdict='incorrect', note='Held')])
            (root/'malin-independent-signed-600.json').write_text(json.dumps(proof))
            self.assertIsNone(signed_review_pass(root, row, 'malin'))
            self.assertIsNone(signed_review_pass(root, row, 'axel'))


if __name__ == '__main__':
    unittest.main()
