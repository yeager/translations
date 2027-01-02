import json
import os
import tempfile
import subprocess
import sqlite3
import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_legacy_model_review import (atomic_json, checked_result, digest, run,
                                      pair_hash, validate_report, validate_row,
                                      verified_model_pass)
from ddtp_model_account_review import segments
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_workbench_semantic_stage import comparison_metadata
from ddtp_legacy_review_batch import bind, evidence_digest
from linta_ddtp_batch import LINTER


class LocalModelReviewTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.row = dict(package='example', original_short='A test tool',
                        original_long=' Tests source files.\n .\n Reports errors.',
                        candidate_short='Ett testverktyg',
                        candidate_long=' Testar källfiler.\n .\n Rapporterar fel.')
        self.row['source_sha256'] = sha(self.row['original_short'], self.row['original_long'])
        self.finding = checked_result(self.row, [dict(index=i, verdict='equivalent',
                              reason=note) for i, note in enumerate((
                              'Test tool matches testverktyg',
                              'Source files matches källfiler',
                              'Errors matches fel'))])
        self.batch = self.root/'DDTP-legacy-independent-900.json'
        self.qa = self.root/'DDTP-legacy-independent-900-alla-granskningar.json'
        self.report = self.root/'model-local-legacy-900.json'
        atomic_json(self.batch, [self.row])
        revision=subprocess.check_output(['git','-C',str(LINTER.parent),
                                          'rev-parse','HEAD'],text=True).strip()
        atomic_json(self.qa, dict(batch_sha256=digest(self.batch),
                   linter_revision=revision,all_five_reports_current=1,
                   tools=['svlang','hunspell-sv','swedish-tm','l10n-lint',
                          'swedish-foss-terminology']))
        atomic_json(self.report, dict(reviewer_kind='local_model',model='qwen3-local',
                   independent_account_review=False,batch=self.batch.name,
                   batch_sha256=digest(self.batch),qa_report=self.qa.name,
                   qa_sha256=digest(self.qa),signed_source_verified=True,
                   rows=[self.finding]))
        self.entry = dict(item=self.row, source_sha256=self.row['source_sha256'],
                          candidate_sha256=candidate_sha(self.row),manual_note='Author source check',
                          separate_local_comparison=dict(method='separate_local_model',
                              report=self.report.name,report_sha256=digest(self.report),
                              passed=True,independent_account_review=False))

    def test_complete_report_gives_local_second_pass(self):
        self.assertEqual(len(validate_report(self.batch,self.qa,self.report)),1)
        self.assertTrue(verified_model_pass(self.entry,self.root))
        # comparison_metadata normally resolves the live workspace. A local
        # exact verification remains separately testable without that path.
        self.assertEqual([s['pair_sha256'] for s in self.finding['segments']],
                         [pair_hash(pair) for pair in segments(self.row)])

    def test_import_does_not_redirect_other_model_workers(self):
        env=dict(os.environ,DDTP_MODEL_URL='http://127.0.0.1:8080/v1/chat/completions',
                 DDTP_MODEL_LOCK='/tmp/existing-model.lock',DDTP_MODEL_PRIORITY='critical')
        out=subprocess.check_output(['python3','-c',
            'import os,ddtp_legacy_model_review; print(os.environ["DDTP_MODEL_URL"],'
            'os.environ["DDTP_MODEL_LOCK"],os.environ["DDTP_MODEL_PRIORITY"])'],
            env=env,text=True)
        self.assertEqual(out.strip(),
            'http://127.0.0.1:8080/v1/chat/completions /tmp/existing-model.lock critical')

    def test_missing_segment_and_changed_candidate_rejected(self):
        bad=dict(self.finding,segments=self.finding['segments'][:-1])
        with self.assertRaises(ValueError):validate_row(self.row,bad)
        changed=dict(self.row,candidate_short='Ett annat verktyg')
        with self.assertRaises(ValueError):validate_row(changed,self.finding)

    def test_stale_report_and_generic_reason_rejected(self):
        self.entry['separate_local_comparison']['report_sha256']='0'*64
        self.assertFalse(verified_model_pass(self.entry,self.root))
        finding=json.loads(json.dumps(self.finding))
        finding['segments'][0]['reason']='same meaning'
        with self.assertRaises(ValueError):validate_row(self.row,finding)

    def test_no_account_or_person_provenance(self):
        data=json.loads(self.report.read_text())
        data['independent_account_review']=True
        atomic_json(self.report,data)
        with self.assertRaises(ValueError):validate_report(self.batch,self.qa,self.report)
        self.assertFalse(verified_model_pass(self.entry,self.root))

    def test_model_binder_records_model_not_agent(self):
        import time
        from ddtp_build_debian_fallback import INDEX
        self.row['description_md5']='abc'
        atomic_json(self.batch,[self.row])
        qa=json.loads(self.qa.read_text())
        qa.update(batch_sha256=digest(self.batch),rows=[dict(package='example',
                  source_sha256=self.row['source_sha256'],
                  candidate_sha256=candidate_sha(self.row),
                  all_five_reports_current=True,lint_errors=[],lint_warnings=[])])
        atomic_json(self.qa,qa)
        report=json.loads(self.report.read_text())
        report.update(batch_sha256=digest(self.batch),qa_sha256=digest(self.qa))
        atomic_json(self.report,report)
        entry=dict(self.entry,status='local_assistant_compared',protocol=None,
                   package='example',compared_at=time.time(),
                   separate_local_comparison=None,independent_account_review=False)
        entry['item']=self.row
        raw=json.dumps(entry)
        manifest=dict(batch_sha256=digest(self.batch),release_sha256='a'*64,
                      rows=[dict(package='example',source_sha256=self.row['source_sha256'],
                      candidate_sha256=candidate_sha(self.row),
                      evidence_sha256=evidence_digest(raw))])
        atomic_json(self.batch.with_suffix('.manifest.json'),manifest)
        path=self.root/'queue.sqlite3'
        db=sqlite3.connect(path)
        db.execute('CREATE TABLE jobs(package TEXT,source TEXT,candidate TEXT,item TEXT,evidence TEXT,status TEXT,retry REAL)')
        db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,0)',('example',self.row['source_sha256'],
                   candidate_sha(self.row),json.dumps(self.row),raw,'assistant_compared'))
        db.commit();db.close()
        with patch('ddtp_legacy_review_batch.verify_indexes'), \
             patch('ddtp_legacy_review_batch.verify_sources'), \
             patch('ddtp_offline_live_lookup.signed_swedish',return_value=set()), \
             patch('ddtp_legacy_review_batch.connect',side_effect=lambda:sqlite3.connect(path)), \
             patch('ddtp_workbench_semantic_stage.comparison_metadata',
                   return_value=dict(second_pass_checked=True)):
            self.assertEqual(bind(self.batch,self.report,apply=True),1)
        db=sqlite3.connect(path)
        status,raw=db.execute('SELECT status,evidence FROM jobs').fetchone();db.close()
        separate=json.loads(raw)['separate_local_comparison']
        self.assertEqual(status,'assistant_compared')
        self.assertEqual(separate['method'],'separate_local_model')
        self.assertFalse(separate['independent_account_review'])
        self.assertNotIn('role',separate)
        self.assertEqual(len(separate['segments']),3)

    def test_worker_checkpoints_and_resumes_exact_revision(self):
        self.report.unlink()
        atomic_json(self.batch.with_suffix('.manifest.json'),
                    dict(batch_sha256=digest(self.batch)))
        result=[dict(index=i,verdict='equivalent',reason=s['reason'])
                for i,s in enumerate(self.finding['segments'])]
        def fake(group):
            return {group[0][1]:result},{}
        with patch('ddtp_legacy_model_review.ROOT',self.root), \
             patch('ddtp_legacy_model_review.CHECKPOINT',self.root/'checkpoints'), \
             patch('ddtp_build_debian_fallback.verify_indexes'), \
             patch('ddtp_legacy_review_batch.verify_sources'), \
             patch.dict(os.environ, {'DDTP_MODEL_URL':'http://127.0.0.1:8081/v1/chat/completions',
                        'DDTP_MODEL_LOCK':str(Path(__file__).resolve().with_name('.ddtp-model-malin-inference.lock')),
                        'DDTP_MODEL_PRIORITY':'background'}), \
             patch('ddtp_legacy_model_review.compare_group_resilient',side_effect=fake):
            self.assertEqual(run(self.batch,max_groups=1),1)
            self.assertTrue((self.root/'model-local-legacy-900.json').is_file())
            self.assertEqual(run(self.batch,max_groups=1),0)
            qa=json.loads(self.qa.read_text())
            qa['linter_revision']='stale'
            atomic_json(self.qa,qa)
            with self.assertRaises(ValueError):run(self.batch,max_groups=1)

    def test_human_report_arriving_during_model_work_wins(self):
        self.report.unlink()
        atomic_json(self.batch.with_suffix('.manifest.json'),
                    dict(batch_sha256=digest(self.batch)))
        def fake(group):
            (self.root/'malin-independent-legacy-900.json').write_text('{}')
            return {group[0][1]:[dict(index=i,verdict='equivalent',reason=s['reason'])
                    for i,s in enumerate(self.finding['segments'])]},{}
        with patch('ddtp_legacy_model_review.ROOT',self.root), \
             patch('ddtp_legacy_model_review.CHECKPOINT',self.root/'checkpoints'), \
             patch('ddtp_build_debian_fallback.verify_indexes'), \
             patch('ddtp_legacy_review_batch.verify_sources'), \
             patch.dict(os.environ, {'DDTP_MODEL_URL':'http://127.0.0.1:8081/v1/chat/completions',
                        'DDTP_MODEL_LOCK':str(Path(__file__).resolve().with_name('.ddtp-model-malin-inference.lock')),
                        'DDTP_MODEL_PRIORITY':'background'}), \
             patch('ddtp_legacy_model_review.compare_group_resilient',side_effect=fake):
            self.assertEqual(run(self.batch,max_groups=1),0)
        self.assertFalse(self.report.exists())
        self.assertEqual(list((self.root/'checkpoints').rglob('*.json')),[])


if __name__=='__main__':unittest.main()
