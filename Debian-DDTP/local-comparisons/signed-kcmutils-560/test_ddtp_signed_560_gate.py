import json
import shutil
import tempfile
import unittest
from pathlib import Path
from ddtp_submit_signed_corrections import signed_previous

SOURCE=Path(__file__).resolve().parent/'.ddtp-signed-qa/staged-kcmutils'

class Signed560GateTests(unittest.TestCase):
    def test_exact_staged_evidence_and_tamper(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)
            for name in ('DDTP-signed-qa-fixes-560.json',
                         'DDTP-signed-qa-fixes-560-alla-granskningar.json',
                         'malin-independent-signed-560.json','signed-predecessor-proof-560.json'):
                shutil.copy2(SOURCE/name,folder/name)
            batch=folder/'DDTP-signed-qa-fixes-560.json'
            row=json.loads(batch.read_text())[0]
            self.assertEqual(signed_previous(row,batch)['package'],'qml6-module-org-kde-kcmutils')
            proof=folder/'malin-independent-signed-560.json'
            data=json.loads(proof.read_text());data['rows'][0]['candidate_sha256']='bad'
            proof.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError,'separate review'):
                signed_previous(row,batch)

if __name__=='__main__':unittest.main()
