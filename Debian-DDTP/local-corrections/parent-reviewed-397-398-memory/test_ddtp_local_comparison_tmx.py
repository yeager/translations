import json
import tempfile
import unittest
from pathlib import Path

from ddtp_agent_review_evidence import text_hash
from ddtp_local_comparison_tmx import digest, rejected_agent_revisions, exclude_rejected_agent_units
import xml.etree.ElementTree as ET


class RejectedRevisionTests(unittest.TestCase):
    def test_only_exact_independently_flagged_revision_is_excluded(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            item = dict(package='example', original_short='Example',
                        original_long=' Description.', candidate_short='Exempel',
                        candidate_long=' Beskrivning.')
            batch = root / 'batch.json'
            batch.write_text(json.dumps([item]))
            source = text_hash(item['original_short'], item['original_long'])
            candidate = text_hash(item['candidate_short'], item['candidate_long'])
            finding = dict(package='example', source_sha256=source,
                           candidate_sha256=candidate, verdict='incorrect', note='Wrong meaning')
            report = dict(batch=batch.name, batch_sha256=digest(batch),
                          reviewer='separate-agent-malin-role', scope='local only',
                          rows=[finding])
            (root / 'malin-independent-test.json').write_text(json.dumps(report))
            self.assertEqual(rejected_agent_revisions(root), {('example', source, candidate)})
            tmx = root / 'test.tmx'
            tmx.write_text('<tmx><body><tu><tuv xml:lang="en"><seg>Example</seg></tuv>'
                           '<tuv xml:lang="sv"><seg>Exempel</seg></tuv></tu>'
                           '<tu><tuv xml:lang="en"><seg>Other</seg></tuv>'
                           '<tuv xml:lang="sv"><seg>Annat</seg></tuv></tu></body></tmx>')
            self.assertEqual(exclude_rejected_agent_units(tmx, root), 1)
            self.assertEqual(len(ET.parse(tmx).findall('.//tu')), 1)
            batch.write_text('[]')
            self.assertEqual(rejected_agent_revisions(root), set())


if __name__ == '__main__':
    unittest.main()
