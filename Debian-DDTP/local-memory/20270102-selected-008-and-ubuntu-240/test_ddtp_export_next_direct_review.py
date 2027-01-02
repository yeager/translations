import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from ddtp_export_next_direct_review import next_packet, eligible, export
from ddtp_queue_correct_worker import sha, candidate_sha


class DirectExportTests(unittest.TestCase):
    def test_packet_size_is_bounded(self):
        for limit in (0, 21):
            with self.assertRaises(ValueError):
                export(limit=limit)

    def test_pending_packet_is_resumed_before_creating_another(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            packet = root / 'DDTP-offline-assistant-current-selected-001.json'
            packet.write_text('[]')
            self.assertEqual(next_packet(root), (packet, True))
            (root / 'malin-independent-offline-assistant-current-selected-001.json').write_text('{}')
            path, resume = next_packet(root)
            self.assertEqual(path.name, 'DDTP-offline-assistant-current-selected-002.json')
            self.assertFalse(resume)

    def test_changed_source_or_unsigned_candidate_rejected(self):
        row = dict(package='example', description_md5='abc', original_short='Example',
                   original_long=' Description.', candidate_short='Exempel',
                   candidate_long=' Beskrivning.')
        source = row['source_sha256'] = sha(row['original_short'], row['original_long'])
        candidate = candidate_sha(row)
        current = {'example': {'abc'}}
        signed = {('example', 'abc', 'Example', ' Description.')}
        with patch('ddtp_export_next_direct_review.requires_scope_review', return_value=False), \
             patch('ddtp_export_next_direct_review.source_held', return_value=False), \
             patch('ddtp_export_next_direct_review.revision_blocked', return_value=False), \
             patch('ddtp_export_next_direct_review.validate'):
            self.assertTrue(eligible(row, source, candidate, current, signed, set()))
            self.assertFalse(eligible(row, source, 'changed', current, signed, set()))
            self.assertFalse(eligible(row, source, candidate, current, set(), set()))


if __name__ == '__main__':
    unittest.main()
