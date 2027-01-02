import json
import shutil
import tempfile
import unittest
from pathlib import Path

from ddtp_submit_signed_corrections import signed_previous


ROOT = Path(__file__).resolve().parent


class Signed569570GateTests(unittest.TestCase):
    def test_exact_evidence_and_tampering(self):
        for serial, package in ((569, 'xfce4-screenshooter'), (570, 'python3-pluggy')):
            with self.subTest(serial=serial), tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp)
                source = ROOT / f'.ddtp-signed-qa/staged-{serial}'
                names = (f'DDTP-signed-qa-fixes-{serial}.json',
                         f'DDTP-signed-qa-fixes-{serial}-alla-granskningar.json',
                         f'malin-independent-signed-{serial}.json',
                         f'signed-predecessor-proof-{serial}.json')
                for name in names:
                    shutil.copy2(source / name, folder / name)
                batch = folder / names[0]
                row = json.loads(batch.read_text())[0]
                self.assertEqual(signed_previous(row, batch)['package'], package)

                proof = folder / names[2]
                original = proof.read_text()
                data = json.loads(original)
                data['rows'][0]['candidate_sha256'] = 'bad'
                proof.write_text(json.dumps(data))
                with self.assertRaisesRegex(ValueError, 'separate review'):
                    signed_previous(row, batch)
                proof.write_text(original)

                qa = folder / names[1]
                data = json.loads(qa.read_text())
                if serial == 569:
                    data['rows'][0]['lint_warnings'] = [{'rule': 'forbidden-term'}]
                else:
                    data['rows'][0]['lint_warnings'].append(
                        {'rule': 'duplicate-words', 'field': 'paragraph-3'})
                qa.write_text(json.dumps(data))
                with self.assertRaisesRegex(ValueError, 'separate review'):
                    signed_previous(row, batch)


if __name__ == '__main__':
    unittest.main()
