import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from ddtp_alla_granskningar import lint_report_current
from linta_ddtp_batch import LINTER

class ReuseTests(unittest.TestCase):
 def test_requires_exact_batch_and_linter(self):
  rev=subprocess.check_output(['git','-C',str(LINTER.parent),'rev-parse','HEAD'],text=True).strip()
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'report.json'
   p.write_text(json.dumps(dict(batch_sha256='abc',linter_revision=rev,issues=[])))
   self.assertTrue(lint_report_current(p,'abc'))
   self.assertFalse(lint_report_current(p,'different'))
   p.write_text(json.dumps(dict(batch_sha256='abc',linter_revision='old',issues=[])))
   self.assertFalse(lint_report_current(p,'abc'))
   p.write_text('{')
   self.assertFalse(lint_report_current(p,'abc'))
if __name__=='__main__':unittest.main()
