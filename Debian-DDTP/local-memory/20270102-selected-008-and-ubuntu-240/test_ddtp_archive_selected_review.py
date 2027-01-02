import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from ddtp_archive_selected_review import evidence, TOOLS, digest
from ddtp_queue_correct_worker import sha, candidate_sha


class ArchiveSelectedTests(unittest.TestCase):
    def test_hash_bound_packet_and_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            batch = root / 'DDTP-offline-assistant-current-selected-001.json'
            row = dict(package='example', original_short='Example', original_long=' Text.',
                       candidate_short='Exempel', candidate_long=' Text.')
            row['source_sha256'] = sha(row['original_short'], row['original_long'])
            batch.write_text(json.dumps([row]))
            qa = batch.with_name(batch.stem + '-alla-granskningar.json')
            qa.write_text(json.dumps(dict(batch_sha256=digest(batch), tools=list(TOOLS),
                                          all_five_reports_current=1)))
            proof = root / 'malin-independent-offline-assistant-current-selected-001.json'
            proof.write_text(json.dumps(dict(batch=batch.name, batch_sha256=digest(batch),
                qa_report=qa.name, qa_sha256=digest(qa), signed_source_verified=True,
                reviewer='separate-agent-malin-role', scope='local only',
                rows=[dict(package='example', source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row), verdict='equivalent', note='Checked')])) )
            for suffix in ('-l10n-lint.json', '-terminologi.jsonl',
                           '-terminologi.sources.json', '.sprakcheck.jsonl'):
                batch.with_name(batch.stem + suffix).touch()
            self.assertEqual(len(evidence(root, 1)), 7)
            qa.write_text('{}')
            with self.assertRaises((ValueError, KeyError)):
                evidence(root, 1)


if __name__ == '__main__':
    unittest.main()
