import json
import shutil
import tempfile
import unittest
from pathlib import Path

from ddtp_submit_signed_corrections import signed_previous


SOURCE = Path(__file__).resolve().parent / '.ddtp-signed-qa/staged-564'


class Signed564GateTests(unittest.TestCase):
    def test_exact_evidence_and_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            names = ('DDTP-signed-qa-fixes-564.json',
                     'DDTP-signed-qa-fixes-564-alla-granskningar.json',
                     'malin-independent-signed-564.json',
                     'signed-predecessor-proof-564.json')
            for name in names:
                shutil.copy2(SOURCE / name, folder / name)
            batch = folder / names[0]
            row = json.loads(batch.read_text())[0]
            self.assertEqual(signed_previous(row, batch)['package'], 'g++-17')

            proof = folder / names[2]
            data = json.loads(proof.read_text())
            data['rows'][0]['candidate_sha256'] = 'bad'
            proof.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'separate review'):
                signed_previous(row, batch)

            shutil.copy2(SOURCE / names[2], proof)
            qa = folder / names[1]
            data = json.loads(qa.read_text())
            data['rows'][0]['lint_warnings'] = [{'rule': 'test'}]
            qa.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'separate review'):
                signed_previous(row, batch)


if __name__ == '__main__':
    unittest.main()
