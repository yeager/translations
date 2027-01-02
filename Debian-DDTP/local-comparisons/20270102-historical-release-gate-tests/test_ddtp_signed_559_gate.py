import json
import shutil
import tempfile
import unittest
from pathlib import Path
from ddtp_submit_signed_corrections import signed_previous

SOURCE=Path(__file__).resolve().parent/'.ddtp-signed-qa/staged-gcc-cxx'

class Signed559GateTests(unittest.TestCase):
    def test_exact_staged_evidence_and_tamper(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)
            for name in ('DDTP-signed-qa-fixes-559.json',
                         'DDTP-signed-qa-fixes-559-alla-granskningar.json',
                         'malin-independent-signed-559.json','signed-predecessor-proof-559.json'):
                shutil.copy2(SOURCE/name,folder/name)
            batch=folder/'DDTP-signed-qa-fixes-559.json'
            row=json.loads(batch.read_text())[0]
            # Historical fixtures must never authorize writes against a newer release.
            import hashlib
            from ddtp_build_debian_fallback import INDEX
            current = hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
            if row['release_sha256'] == current:
                self.assertEqual(signed_previous(row,batch)['package'],'g++-17')
            else:
                with self.assertRaisesRegex(ValueError,'Signed predecessor changed'):
                    signed_previous(row,batch)
            proof=folder/'malin-independent-signed-559.json'
            data=json.loads(proof.read_text());data['rows'][0]['candidate_sha256']='bad'
            proof.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError,'separate review'):
                signed_previous(row,batch)

if __name__=='__main__':unittest.main()
