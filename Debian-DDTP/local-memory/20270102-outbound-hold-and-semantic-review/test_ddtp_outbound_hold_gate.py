import unittest
from unittest.mock import patch
import ddtp_outbound_hold_gate as gate

ROW = {'package': 'sample', 'source_sha256': 'source',
       'candidate_short': 'short', 'candidate_long': ' long'}


class OutboundHoldGateTests(unittest.TestCase):
    @patch.object(gate, 'candidate_sha', return_value='candidate')
    @patch.object(gate, 'blocked_revisions', return_value={('sample', 'source', 'candidate')})
    @patch.object(gate, 'semantic_hold', return_value=None)
    @patch.object(gate, 'source_held', return_value=False)
    def test_exact_manual_hold_blocks(self, *_):
        with self.assertRaisesRegex(ValueError, 'manual source-comparison hold'):
            gate.require_unheld(ROW)

    @patch.object(gate, 'candidate_sha', return_value='other')
    @patch.object(gate, 'blocked_revisions', return_value={('sample', 'source', 'candidate')})
    @patch.object(gate, 'semantic_hold', return_value=None)
    @patch.object(gate, 'source_held', return_value=False)
    def test_different_candidate_does_not_inherit_manual_hold(self, *_):
        gate.require_unheld(ROW)

    @patch.object(gate, 'blocked_revisions', return_value=set())
    @patch.object(gate, 'semantic_hold', return_value='known defect')
    @patch.object(gate, 'source_held', return_value=False)
    def test_semantic_hold_blocks(self, *_):
        with self.assertRaisesRegex(ValueError, 'known defect'):
            gate.require_unheld(ROW)

    @patch.object(gate, 'blocked_revisions', return_value=set())
    @patch.object(gate, 'semantic_hold', return_value=None)
    @patch.object(gate, 'source_held', return_value=True)
    def test_source_hold_blocks(self, *_):
        with self.assertRaisesRegex(ValueError, 'source hold'):
            gate.require_unheld(ROW)


if __name__ == '__main__':
    unittest.main()
