import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from ddtp_alla_granskningar import covers
from ddtp_svensk_sprakcheck import sha

class ResumeTests(unittest.TestCase):
    def test_partial_checkpoint_and_stale_hash(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'sample.json'
            rows=[dict(package='example-a',source_sha256='a',candidate_short='Text',
                       candidate_long='En svensk mening.',advisory_only=True),
                  dict(package='example-b',source_sha256='b',candidate_short='Fil',
                       candidate_long='En annan mening.',advisory_only=True)]
            p.write_text(json.dumps(rows))
            report=p.with_name('sample.sprakcheck.jsonl')
            first=dict(package='example-a',source_sha256='a',
                       candidate_sha256=sha('Text\nEn svensk mening.'),marker='reused',
                       svlang={},hunspell_unknown=[])
            report.write_text(json.dumps(first)+'\n{"truncated"')
            self.assertFalse(covers(report,rows))
            subprocess.run(['python3','ddtp_svensk_sprakcheck.py',str(p),'--resume'],check=True)
            data=[json.loads(line) for line in report.read_text().splitlines()]
            self.assertEqual(data[0]['marker'],'reused')
            self.assertFalse(data[1].get('tool_error'))
            self.assertTrue(covers(report,rows))
            rows[0]['candidate_long']='Ändrad text.'
            self.assertFalse(covers(report,rows))

if __name__=='__main__':unittest.main()
