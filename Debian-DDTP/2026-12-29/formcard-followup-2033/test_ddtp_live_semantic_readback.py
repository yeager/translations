import unittest
import tempfile,json
from pathlib import Path
from ddtp_live_semantic_readback import matches, source_assessments

class ReadbackTests(unittest.TestCase):
    def test_assessments_require_exact_revision_and_method(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'assessments.jsonl'
            row=dict(revision='rev',package='example',source_sha256='src',candidate_sha256='cand',
                     status='source_equivalent',method='assistant_source_comparison',note='Compared source')
            p.write_text(json.dumps(row)+'\n'+json.dumps(dict(row,method='unknown'))+'\n')
            self.assertEqual(source_assessments(p),{('rev','example','src','cand')})

    def test_reflow_is_allowed_but_content_and_paragraphs_must_match(self):
        row=dict(original_short='Short',original_long='First paragraph\n .\nSecond paragraph',
                 candidate_short='Kort',candidate_long='Första stycket\n .\nAndra stycket')
        page=dict(short_orig='Short',long_orig='First\nparagraph\n .\nSecond paragraph',
                  short_trans='Kort',long_trans='Första stycket\n .\nAndra\nstycket')
        self.assertTrue(matches(page,row))
        self.assertFalse(matches(dict(page,long_trans='Första stycket Andra stycket'),row))
        self.assertFalse(matches(dict(page,short_trans='Annat'),row))

if __name__=='__main__':unittest.main()
