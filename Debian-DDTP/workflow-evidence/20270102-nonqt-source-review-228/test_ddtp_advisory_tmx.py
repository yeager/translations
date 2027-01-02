import hashlib
import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from ddtp_advisory_tmx import digest, export


class AdvisoryTmxTest(unittest.TestCase):
    def test_hash_bound_latest_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for number, target in [(1,'gammal'),(2,'ny')]:
                row = dict(package='example',original_short='source',original_long='text',
                           candidate_short=target,candidate_long='texten',advisory_only=True,
                           language_checked=True,source_sha256=digest('source','text'))
                raw = json.dumps([row]).encode()
                path = root/f'DDTP-advisory-source-review-{number:03}.json'
                path.write_bytes(raw)
                report = dict(batch_sha256=hashlib.sha256(raw).hexdigest(),
                    rows=[dict(package='example',source_sha256=row['source_sha256'],
                    candidate_sha256=digest(target,'texten'),
                    all_five_reports_current=True,lint_errors=[])])
                path.with_name(path.stem+'-alla-granskningar.json').write_text(json.dumps(report))
            out = root/'out.tmx'
            self.assertEqual(export(root,out),2)
            xml = ET.parse(out)
            self.assertIn('ny',[e.text for e in xml.iter('seg')])
            self.assertNotIn('gammal',[e.text for e in xml.iter('seg')])
            path.write_text('[]')
            with self.assertRaisesRegex(ValueError,'Batch hash mismatch'):
                export(root,out)


if __name__ == '__main__':
    unittest.main()
