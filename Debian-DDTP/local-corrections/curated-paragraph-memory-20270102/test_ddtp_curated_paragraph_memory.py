import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from ddtp_curated_paragraph_memory import apply,build,migrate,independently_reviewed_rows
from ddtp_queue_correct_worker import sha,candidate_sha


def row():
    return dict(package='example',original_short='Example',
                original_long=' A source paragraph long enough for reuse.',
                candidate_short='Exempel',candidate_long=' En granskad svensk beskrivning.')


class CuratedMemoryTests(unittest.TestCase):
    def test_separate_review_requires_exact_qa_and_positive_finding(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); r=row()
            source=sha(r['original_short'],r['original_long'])
            candidate=candidate_sha(r)
            r['source_sha256']=source
            batch=root/'batch.json'; batch.write_text(json.dumps([r]))
            digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
            tools={t:True for t in ('svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology')}
            qa=root/'qa.json'
            qa.write_text(json.dumps(dict(batch_sha256=digest(batch),rows=[
                dict(package='example',source_sha256=source,candidate_sha256=candidate,
                     all_five_reports_current=True,tools_current=tools,lint_errors=[],lint_warnings=[])])))
            report=root/'malin-independent-test.json'
            data=dict(batch=batch.name,batch_sha256=digest(batch),qa_report=qa.name,qa_sha256=digest(qa),
                      reviewer='separate-agent-malin-role',scope='local only',signed_source_verified=True,
                      rows=[dict(package='example',source_sha256=source,candidate_sha256=candidate,
                                 verdict='equivalent',note='Meaning preserved.')])
            report.write_text(json.dumps(data))
            self.assertEqual(len(list(independently_reviewed_rows(root))),1)
            data['rows'][0]['verdict']='uncertain'; report.write_text(json.dumps(data))
            self.assertEqual(list(independently_reviewed_rows(root)),[])
            data['rows'][0]['verdict']='equivalent'; report.write_text(json.dumps(data))
            qa.write_text('{}')
            self.assertEqual(list(independently_reviewed_rows(root)),[])

    def test_build_requires_bound_qa(self):
        with tempfile.TemporaryDirectory() as tmp, patch('ddtp_curated_paragraph_memory.BATCHES',('test',)):
            root=Path(tmp);r=row();p=root/'batch-test.json'
            p.write_text(json.dumps([r]))
            q=dict(package='example',source_sha256=sha(r['original_short'],r['original_long']),
                   candidate_sha256=candidate_sha(r),all_five_reports_current=True,lint_errors=[])
            report=root/'batch-test-alla-granskningar.json'
            report.write_text(json.dumps(dict(batch_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),rows=[q])))
            self.assertEqual(len(build(root)),1)
            q['lint_errors']=['error']
            report.write_text(json.dumps(dict(batch_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),rows=[q])))
            with self.assertRaises(ValueError):build(root)

    def test_only_exact_paragraph_and_provenance(self):
        r=row();key=r['original_long'].strip()
        memory={key:('En granskad svensk text.',dict(batch='test',package='example'))}
        updated=apply(r,memory)
        self.assertEqual(updated['curated_paragraph_references'][0]['paragraph'],0)
        self.assertFalse(updated['language_checked'])
        self.assertFalse(updated['second_pass_checked'])
        changed=dict(r,original_long=' A different source paragraph.')
        self.assertEqual(apply(changed,memory),changed)

    def test_ambiguous_structure_is_preserved(self):
        r=dict(row(),original_long=' A first paragraph.\n .\n Another paragraph.')
        self.assertEqual(apply(r,{}),r)


if __name__=='__main__':unittest.main()
