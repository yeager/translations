import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_accept_legacy_literal_qa import warnings_for, accept
from ddtp_queue_correct_worker import candidate_sha, sha


class LiteralExceptionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root=Path(self.tmp.name)
        self.batch=root/'batch.json';self.qa=root/'batch-alla-granskningar.json'
        self.author=root/'author.json';self.review=root/'malin.json'
        for path in (self.batch,self.qa,self.author,self.review):path.write_text('{}')
        self.row=dict(package='python3-fastjsonschema',original_short='JSON drafts 04/06/07',
                      original_long=' Validation.',candidate_short='JSON-utkast 04/06/07',
                      candidate_long=' Validering.',description_md5='abc',popcon_rank=1)
        self.row['source_sha256']=sha(self.row['original_short'],self.row['original_long'])
        self.row['previous_candidate_sha256']=candidate_sha(self.row)
        self.check=dict(source_sha256=self.row['source_sha256'],
                        candidate_sha256=candidate_sha(self.row),all_five_reports_current=True,
                        lint_errors=[],lint_warnings=[dict(rule='date-format',field='short')])
        self.db=sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE jobs(package TEXT,source TEXT,candidate TEXT,rank INTEGER,'
                        'release TEXT,item TEXT,status TEXT,evidence TEXT,retry REAL DEFAULT 0)')
        self.old=dict(self.row,live_source_checked=False)
        self.evidence=dict(status='local_assistant_compared',
                           source_sha256=self.row['source_sha256'],
                           candidate_sha256=candidate_sha(self.row),
                           independent_account_review=False)
        self.db.execute('INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) '
                        'VALUES(?,?,?,?,?,?,?,?)',
                        (self.row['package'],self.row['source_sha256'],candidate_sha(self.row),1,'old',
                         json.dumps(self.old), 'needs_check',json.dumps(self.evidence)))
        self.db.commit()
        self.authors={self.row['package']:dict(note='04/06/07 are version IDs.')}
        self.findings={self.row['package']:dict(note='Independent ID check.')}

    def test_only_exact_warning_and_literal(self):
        with patch('ddtp_accept_legacy_literal_qa.source_held',return_value=False), \
             patch('ddtp_accept_legacy_literal_qa.requires_scope_review',return_value=False), \
             patch('ddtp_accept_legacy_literal_qa.validate',return_value=None):
            self.assertEqual(len(warnings_for(self.row,self.check)),1)
            with self.assertRaises(ValueError):
                warnings_for(self.row,dict(self.check,lint_warnings=[dict(rule='typo',field='short')]))
            with self.assertRaises(ValueError):
                warnings_for(dict(self.row,candidate_short='JSON-utkast 04/06'),self.check)

    def run_accept(self,apply=True):
        with patch('ddtp_accept_legacy_literal_qa.previous_finding',
                   return_value={'verdict':'equivalent'}), \
             patch('ddtp_accept_legacy_literal_qa.blocked_revisions',return_value=set()):
            return accept(self.db,[self.row],{self.row['package']:self.check},self.authors,
                          self.findings,self.qa,self.author,self.review,[],'new',set(),apply=apply)

    def test_exact_unchanged_candidate_cas(self):
        self.assertEqual(self.run_accept(False),[('python3-fastjsonschema','would_accept_locally')])
        self.assertEqual(self.db.execute('SELECT status FROM jobs').fetchone()[0],'needs_check')
        self.assertEqual(self.run_accept(),[('python3-fastjsonschema','accepted_locally')])
        status,evidence=self.db.execute('SELECT status,evidence FROM jobs').fetchone()
        self.assertEqual(status,'assistant_compared')
        self.assertEqual(json.loads(evidence)['qa_literal_exception']['warnings'],
                         self.check['lint_warnings'])
        with self.assertRaises(ValueError):self.run_accept()

    def test_changed_evidence_and_published_rejected(self):
        self.db.execute('UPDATE jobs SET evidence=?',(json.dumps(dict(self.evidence,
                                                       independent_account_review=True)),))
        self.db.commit()
        with self.assertRaises(ValueError):self.run_accept()
        self.db.execute('UPDATE jobs SET evidence=?',(json.dumps(self.evidence),));self.db.commit()
        with patch('ddtp_accept_legacy_literal_qa.previous_finding',
                   return_value={'verdict':'equivalent'}), \
             patch('ddtp_accept_legacy_literal_qa.blocked_revisions',return_value=set()):
            with self.assertRaises(ValueError):
                accept(self.db,[self.row],{self.row['package']:self.check},self.authors,
                       self.findings,self.qa,self.author,self.review,[],'new',{'abc'},apply=True)


if __name__=='__main__':unittest.main()
