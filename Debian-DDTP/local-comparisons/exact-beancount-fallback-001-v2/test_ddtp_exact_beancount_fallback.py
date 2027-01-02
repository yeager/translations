import json
import unittest
from pathlib import Path
from ddtp_exact_beancount_fallback import build
from ddtp_send_parallel import validate

ROOT=Path(__file__).resolve().parent

class BeancountTemplateTests(unittest.TestCase):
    def test_only_exact_signed_source_patterns_generate_drafts(self):
        rows=json.loads((ROOT/'DDTP-debian-fallback-088-utkast.json').read_text())
        drafts=json.loads((ROOT/'DDTP-exact-beancount-fallback-001.json').read_text())
        signed={d['description_md5']:d['original_long'] for d in drafts}
        actual=build(rows,signed)
        self.assertEqual({r['package'] for r in actual},{'beancount','python3-beancount'})
        self.assertTrue(all(not r['second_pass_checked'] and r['advisory_only'] for r in actual))
        for row in actual:
            validate(dict(row,language_checked=True))
        changed=[dict(r) for r in rows]
        for r in changed:
            if r['package']=='beancount':r['original_paragraphs']=['Changed meaning']
        self.assertEqual([r['package'] for r in build(changed,signed)],['python3-beancount'])

if __name__=='__main__':unittest.main()
