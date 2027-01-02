import json
import unittest
import ddtp_replace_ubuntu_reviewed_002 as r

class LiteralTest(unittest.TestCase):
 def test_only_exact_reviewed_literal(self):
  row=next(x for x in json.load(open('DDTP-ubuntu-reuse-local-audit-002-corrected-040-059.json')) if x['package']=='libtemplate-plugin-lingua-en-inflect-perl')
  q=next(x for x in json.load(open('DDTP-ubuntu-reuse-local-audit-002-corrected-040-059-alla-granskningar.json'))['rows'] if x['package']==row['package'])
  a=next(x for x in json.load(open('DDTP-ubuntu-reuse-local-audit-002-corrected-040-059-author.json'))['rows'] if x['package']==row['package'])
  v=next(x for x in json.load(open('malin-independent-ubuntu-reuse-002-corrected-040-059.json'))['rows'] if x['package']==row['package'])
  self.assertTrue(r.literal_warning_ok(row,q,a,v))
  self.assertFalse(r.literal_warning_ok(dict(row,candidate_long=row['candidate_long']+'x'),q,a,v))
  self.assertFalse(r.literal_warning_ok(row,dict(q,lint_warnings=q['lint_warnings']*2),a,v))
  self.assertFalse(r.literal_warning_ok(row,q,a,dict(v,warning_verdict='uncertain')))

if __name__=='__main__':unittest.main()
