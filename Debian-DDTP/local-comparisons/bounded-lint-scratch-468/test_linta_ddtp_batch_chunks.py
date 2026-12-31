import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import linta_ddtp_batch as lint

class ChunkTests(unittest.TestCase):
 def test_bounded_and_complete(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'batch.json'
   p.write_text(json.dumps([{'package':str(i)} for i in range(1001)]))
   sizes=[]
   def chunk(rows):
    sizes.append(len(rows))
    return {'entries_checked':len(rows),'errors':1,'warnings':2},[{'package':rows[-1]['package']}],1
   with patch.object(lint,'lint_chunk',side_effect=chunk):
    result=lint.lint(p)
   self.assertEqual(sizes,[500,500,1])
   self.assertEqual(result['catalog_entries'],1001)
   self.assertEqual(result['errors'],6)
   self.assertEqual(result['warnings'],6)
   self.assertEqual([x['package'] for x in result['issues']],['499','999','1000'])
 def test_real_catalog(self):
  rows=[dict(package='example',original_short='A library',original_long='A useful library.',
             candidate_short='Ett bibliotek',candidate_long='Ett användbart bibliotek.')]
  findings,issues,structural=lint.lint_chunk(rows)
  self.assertGreater(findings['entries_checked'],0)
  self.assertEqual(structural,0)
if __name__=='__main__':unittest.main()
