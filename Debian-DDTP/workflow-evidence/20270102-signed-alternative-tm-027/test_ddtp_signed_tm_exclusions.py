import hashlib
import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from ddtp_sync_translation_memory import exclude_flagged_signed_units, digest


class SignedTmExclusionsTest(unittest.TestCase):
    def test_exact_pair_only_and_bound_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row = dict(package='example', original_short='Short', original_long='Long',
                       signed_short='Kort', signed_long='Fel',
                       signed_source_sha256=digest('Short', 'Long'),
                       signed_candidate_sha256=digest('Kort', 'Fel'))
            evidence = root / 'DDTP-signed-present-alternative-evidence-001.json'
            evidence.write_text(json.dumps(dict(rows=[row])))
            report = root / 'DDTP-signed-present-alternative-semantics-001.json'
            report.write_text(json.dumps(dict(evidence_sha256=hashlib.sha256(evidence.read_bytes()).hexdigest(),
                findings=[dict(row, status='correction_recommended')])))
            tmx = root / 'signed.tmx'
            tmx.write_text('<tmx><body><tu><tuv xml:lang="en"><seg>Long</seg></tuv>'
                '<tuv xml:lang="sv"><seg>Fel</seg></tuv></tu><tu>'
                '<tuv xml:lang="en"><seg>Long</seg></tuv>'
                '<tuv xml:lang="sv"><seg>Rätt</seg></tuv></tu></body></tmx>')
            self.assertEqual(exclude_flagged_signed_units(tmx, root), 1)
            self.assertEqual(len(ET.parse(tmx).findall('./body/tu')), 1)
            evidence.write_text('{}')
            with self.assertRaises(ValueError):
                exclude_flagged_signed_units(tmx, root)


if __name__ == '__main__':
    unittest.main()
