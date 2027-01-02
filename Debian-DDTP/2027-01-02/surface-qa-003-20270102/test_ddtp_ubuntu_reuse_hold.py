import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_ubuntu_reuse_hold as hold
from ddtp_package_flags import blocked_revisions


class UbuntuHoldTest(unittest.TestCase):
    def test_journal_preserves_other_holds_and_resolves_only_own(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'flags.jsonl'
            row=dict(package='p',source_sha256='s',candidate_sha256='unused',
                     candidate_short='Exempel',candidate_long=' text')
            key=hold.event(row,'manual_hold',hold.REASON)
            other=dict(key,package='other',reason='Different issue')
            self.assertEqual(len(hold.append_events([key,other],path)),2)
            self.assertEqual(hold.append_events([key],path),[])
            resolve=dict(key,stage='source_comparison_resolved',reason='Ubuntu 002: proof')
            self.assertEqual(hold.append_events([resolve,dict(resolve,package='other')],path),
                             [('p','s',key['candidate_sha256'])])
            self.assertNotIn(('p','s',key['candidate_sha256']),blocked_revisions(path))
            self.assertIn(('other','s',key['candidate_sha256']),blocked_revisions(path))
            self.assertEqual(hold.append_events([resolve],path),[('p','s',key['candidate_sha256'])])
            self.assertEqual(hold.append_events([key],path),[])

    def test_original_batch_has_durable_exact_holds_or_resolutions(self):
        rows,_=hold.original_rows()
        blocked=blocked_revisions()
        resolved={}
        with hold.PATH.open() as stream:
            for line in stream:
                try:r=json.loads(line)
                except ValueError:continue
                resolved[(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))]=r
        self.assertEqual(len(rows),500)
        for r in rows:
            key=(r['package'],r['source_sha256'],hold.candidate_sha(r))
            self.assertTrue(key in blocked or
                (resolved.get(key,{}).get('stage')=='source_comparison_resolved'
                 and resolved[key].get('reason','').startswith('Ubuntu 002:')))

    def test_batch_003_has_separate_identity_and_durable_holds(self):
        try:
            hold.configure('003')
            rows,_=hold.original_rows()
            blocked=blocked_revisions()
            latest={}
            with hold.PATH.open() as stream:
                for line in stream:
                    try:r=json.loads(line)
                    except ValueError:continue
                    latest[(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))]=r
            self.assertEqual(len(rows),500)
            for r in rows:
                key=(r['package'],r['source_sha256'],hold.candidate_sha(r))
                self.assertTrue(key in blocked or
                    (latest.get(key,{}).get('stage')=='source_comparison_resolved'
                     and latest[key].get('reason','').startswith('Ubuntu 003:')))
            self.assertTrue(hold.REASON.startswith('Ubuntu 003:'))
            with self.assertRaises(ValueError):
                hold.configure('../002')
        finally:
            hold.configure('002')

    def test_rejects_stale_or_misattributed_proofs(self):
        with tempfile.TemporaryDirectory() as temp:
            a,b=Path(temp)/'a.json',Path(temp)/'b.json'
            a.write_text(json.dumps(dict(reviewer='assistant-author-semantic-review',
                batch_sha256='stale',qa_sha256=hold.digest(hold.QA),rows=[])))
            b.write_text(json.dumps(dict(reviewer='separate-agent-malin-role',
                batch_sha256=hold.digest(hold.BATCH),qa_sha256=hold.digest(hold.QA),rows=[])))
            with self.assertRaisesRegex(ValueError,'Stale'):
                hold.release_candidates(a,b)

    def test_rejects_author_as_independent_reviewer(self):
        with tempfile.TemporaryDirectory() as temp:
            a,b=Path(temp)/'a.json',Path(temp)/'b.json'
            data=dict(reviewer='assistant-author-semantic-review',
                batch_sha256=hold.digest(hold.BATCH),qa_sha256=hold.digest(hold.QA),rows=[])
            a.write_text(json.dumps(data));b.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError,'attributed'):
                hold.release_candidates(a,b)

    def test_release_requires_exact_hashes_and_all_author_segments(self):
        row=dict(package='example',original_short='Example',original_long=' source',
                 candidate_short='Exempel',candidate_long=' källa')
        row['source_sha256']=hold.sha(row['original_short'],row['original_long'])
        s,c=row['source_sha256'],hold.candidate_sha(row)
        q=dict(source_sha256=s,candidate_sha256=c,all_five_reports_current=True,
               lint_errors=[],lint_warnings=[])
        common=dict(batch_sha256=hold.digest(hold.BATCH),qa_sha256=hold.digest(hold.QA))
        author=dict(package='example',source_sha256=s,candidate_sha256=c,
                    finding='semantically_equivalent',
                    segments=[dict(field='short',note='Example retained'),
                              dict(field='paragraph-1',note='Source retained')])
        review=dict(package='example',source_sha256=s,candidate_sha256=c,
                    verdict='equivalent',note='Source and target compared')
        with tempfile.TemporaryDirectory() as temp, \
             patch.object(hold,'original_rows',return_value=([row],{'example':q})), \
             patch.object(hold,'source_held',return_value=False), \
             patch.object(hold,'semantic_hold',return_value=False), \
             patch.object(hold,'structure_issues',return_value=[]), \
             patch.object(hold,'validate'):
            a,b=Path(temp)/'a.json',Path(temp)/'b.json'
            def write():
                a.write_text(json.dumps(dict(common,reviewer='assistant-author-semantic-review',rows=[author])))
                b.write_text(json.dumps(dict(common,reviewer='separate-agent-malin-role',
                                             signed_source_verified=True,rows=[review])))
            write()
            self.assertEqual(hold.release_candidates(a,b),[row])
            author['segments'].pop()
            write()
            with self.assertRaisesRegex(ValueError,'Incomplete'):
                hold.release_candidates(a,b)
            author['segments'].append(dict(field='paragraph-1',note='Source retained'))
            review['candidate_sha256']='stale'
            write()
            with self.assertRaisesRegex(ValueError,'stale'):
                hold.release_candidates(a,b)


if __name__=='__main__':unittest.main()
