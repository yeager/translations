import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_current_submitted_revisions import import_websockets_owner_recovery
from ddtp_queue_correct_worker import candidate_sha

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'.ddtp-signed-qa/staged-602/DDTP-signed-qa-fixes-602.json'
QA=BATCH.with_name(BATCH.stem+'-alla-granskningar.json')
JOURNAL=ROOT/'DDTP-websockets-602-owner-recovery.jsonl'
OLDER=ROOT/'.ddtp-signed-qa/staged-600/DDTP-signed-qa-fixes-600.json'


class ImportTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        target=self.root/'.ddtp-signed-qa/staged-602';target.mkdir(parents=True)
        self.batch=target/BATCH.name;self.qa=target/QA.name;self.journal=self.root/JOURNAL.name
        shutil.copyfile(BATCH,self.batch);shutil.copyfile(QA,self.qa);shutil.copyfile(JOURNAL,self.journal)
        self.row=json.loads(self.batch.read_text())[0]
        self.old=dict(self.row,candidate_short='Implementering av WebSocket-protokollet (RFC 6455 och 7692)',
                      candidate_long='  websockets är ett bibliotek för att bygga WebSocket-servrar och klienter i\n  Python med fokus på korrekthet, enkelhet, robusthet och prestanda.\n  .\n  Standardimplementationen bygger på asyncio, Pythons vanliga ramverk för\n  asynkron I/O, och tillhandahåller ett smidigt korutinsbaserat API. Det finns\n  också alternativa implementationer baserade på threading och trio samt\n  ett Sans-I/O-lager för integration i tredjepartsprojekt.\n  .\n  Paketet innehåller också den interaktiva klienten "websockets", som är\n  användbar för att testa en WebSocket-server från en terminal.')
        assert candidate_sha(self.old)==json.loads(self.journal.read_text().splitlines()[-1])['old_candidate_sha256']
        self.records={'python3-websockets':dict(package='python3-websockets',source_sha256=self.row['source_sha256'],
                                               candidate_sha256=candidate_sha(self.old),description_id=330041,
                                               timestamp=1798861577.0884244)}
        self.rows={'python3-websockets':self.old}

    def run_import(self):
        with patch('ddtp_current_submitted_revisions.verify_websockets_saved_historical',return_value=True):
            return import_websockets_owner_recovery(self.root,self.records,self.rows)

    def test_exact_receipt_imports_without_fabricated_account(self):
        self.assertTrue(self.run_import())
        self.assertEqual(candidate_sha(self.rows['python3-websockets']),candidate_sha(self.row))
        self.assertNotIn('account',self.records['python3-websockets'])
        self.assertNotIn('review_count_after',self.records['python3-websockets'])
        self.assertFalse(self.run_import())

    def test_wrong_predecessor_refused(self):
        self.rows['python3-websockets']=dict(self.old,candidate_short='wrong')
        self.assertFalse(self.run_import())

    def test_wrong_owner_or_count_refused(self):
        for field,value in [('owner_after','malin'),('review_count_before',1)]:
            lines=[json.loads(l) for l in JOURNAL.read_text().splitlines()]
            lines[-1][field]=value
            self.journal.write_text(''.join(json.dumps(x)+'\n' for x in lines))
            self.assertFalse(self.run_import())

    def test_incomplete_or_fabricated_journal_refused(self):
        original=[json.loads(l) for l in JOURNAL.read_text().splitlines()]
        for lines in (original[:-1],original[:2]+original[3:],
                      [dict(r,old_candidate_sha256='wrong') if i==4 else r for i,r in enumerate(original)]):
            self.journal.write_text(''.join(json.dumps(x)+'\n' for x in lines))
            self.assertFalse(self.run_import())

    def test_stale_index_source_or_timestamp_refused(self):
        self.records['python3-websockets']['source_sha256']='stale'
        self.assertFalse(self.run_import())
        self.records['python3-websockets']['source_sha256']=self.row['source_sha256']
        self.records['python3-websockets']['timestamp']=1798909999
        self.assertFalse(self.run_import())

    def test_changed_signed_predecessor_refused(self):
        with patch('ddtp_current_submitted_revisions.verify_websockets_saved_historical',return_value=False):
            self.assertFalse(import_websockets_owner_recovery(self.root,self.records,self.rows))

    def test_historical_rollover_exact_current_signed_passes(self):
        from ddtp_current_submitted_revisions import verify_websockets_saved_historical
        qa=json.loads(QA.read_text())
        self.assertTrue(verify_websockets_saved_historical(ROOT,BATCH,qa,self.row))
        from ddtp_signed_published_sources import signed_pairs
        current=dict(signed_pairs()[self.row['description_md5']],candidate_short='different')
        with patch('ddtp_signed_published_sources.signed_pairs',return_value={self.row['description_md5']:current}):
            self.assertFalse(verify_websockets_saved_historical(ROOT,BATCH,qa,self.row))
        current=dict(signed_pairs()[self.row['description_md5']],original_long='different')
        with patch('ddtp_signed_published_sources.signed_pairs',return_value={self.row['description_md5']:current}):
            self.assertFalse(verify_websockets_saved_historical(ROOT,BATCH,qa,self.row))

    def test_historical_inventory_hash_must_match(self):
        from ddtp_current_submitted_revisions import verify_websockets_saved_historical
        qa=json.loads(QA.read_text())
        pinned=ROOT/'.ddtp-signed-qa'/self.row['release_sha256']/self.row['signed_inventory']
        target=self.root/'.ddtp-signed-qa'/self.row['release_sha256']/self.row['signed_inventory']
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(pinned.read_bytes()+b' ')
        self.assertFalse(verify_websockets_saved_historical(self.root,BATCH,qa,self.row))

    def test_stale_qa_refused(self):
        qa=json.loads(self.qa.read_text());qa['rows'][0]['candidate_sha256']='stale';self.qa.write_text(json.dumps(qa))
        self.assertFalse(self.run_import())


if __name__=='__main__':unittest.main()
