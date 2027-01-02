import json
import shutil
import tempfile
import unittest
from pathlib import Path

from ddtp_submit_signed_corrections import signed_previous


SOURCE = Path(__file__).resolve().parent / '.ddtp-signed-qa/staged-563'


class Signed563GateTests(unittest.TestCase):
    def test_exact_evidence_and_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            names = ('DDTP-signed-qa-fixes-563.json',
                     'DDTP-signed-qa-fixes-563-alla-granskningar.json',
                     'malin-independent-signed-563.json',
                     'signed-predecessor-proof-563.json')
            for name in names:
                shutil.copy2(SOURCE / name, folder / name)
            batch = folder / names[0]
            row = json.loads(batch.read_text())[0]
            self.assertEqual(signed_previous(row, batch)['package'], 'ninja-build')

            proof = folder / names[2]
            data = json.loads(proof.read_text())
            data['rows'][0]['candidate_sha256'] = 'bad'
            proof.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'separate review'):
                signed_previous(row, batch)

            shutil.copy2(SOURCE / names[2], proof)
            qa = folder / names[1]
            data = json.loads(qa.read_text())
            data['rows'][0]['lint_warnings'] = [{'rule': 'large-number-grouping'}]
            qa.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'separate review'):
                signed_previous(row, batch)


if __name__ == '__main__':
    unittest.main()
