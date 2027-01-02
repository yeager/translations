import json
import tempfile
import unittest
from pathlib import Path

from ddtp_submit_signed_corrections import ROOT, verify_signed_present_comparison


class SignedPresentComparisonTest(unittest.TestCase):
    def test_exact_and_incomplete_proof(self):
        source = ROOT / 'DDTP-signed-qa-fixes-037.json'
        row = json.loads(source.read_text())[0]
        with tempfile.TemporaryDirectory() as tmp:
            batch = Path(tmp) / source.name
            batch.write_bytes(source.read_bytes())
            proof = batch.with_name(batch.stem + '-semantic.json')
            proof.write_bytes(source.with_name(source.stem + '-semantic.json').read_bytes())
            verify_signed_present_comparison(row, batch)
            data = json.loads(proof.read_text())
            data['rows'][0]['second'].pop()
            proof.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                verify_signed_present_comparison(row, batch)


if __name__ == '__main__':
    unittest.main()
