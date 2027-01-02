import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_recover_websockets_602 as m


class Client:
    def __init__(self, row, old_hash=None):
        self.row=row
        self.note='owner, had 0'
        self.owner='yeager'
        self.short=row['candidate_short']
        self.long='  websockets är ett bibliotek för att bygga WebSocket-servrar och klienter i\n  Python med fokus på korrekthet, enkelhet, robusthet och prestanda.\n  .\n  Standardimplementationen bygger på asyncio, Pythons vanliga ramverk för\n  asynkron I/O, och tillhandahåller ett smidigt korutinsbaserat API. Det finns\n  också alternativa implementationer baserade på threading och trio samt\n  ett Sans-I/O-lager för integration i tredjepartsprojekt.\n  .\n  Paketet innehåller också den interaktiva klienten "websockets", som är\n  användbar för att testa en WebSocket-server från en terminal.'
        assert m.sha(self.short,self.long)==old_hash
    def get_package_statuses(self):
        return {'pending_review':[{'package':m.PACKAGE,'note':self.note},
                                  {'package':m.PACKAGE,'note':self.note}]}
    def _request(self,url):
        return 200,'<a href="forreview/python3-websockets?330041">review</a>'
    def get_review_page(self,name):
        return {'owner':self.owner,'short_orig':self.row['original_short'],
                'long_orig':self.row['original_long'][1:],'short_trans':self.short,
                'long_trans':self.long}


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        self.row,self.old=m.load_evidence()
        self.client=Client(self.row,self.old)

    def test_exact_live_dry_run_never_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            j=Path(tmp)/'journal'
            with patch.object(m,'correct_one',side_effect=AssertionError('write')):
                result=m.run(self.client,journal=j,delay=lambda _:None)
        self.assertEqual(result['status'],'ready_owner_edit')
        self.assertFalse(result['account_action'])

    def test_reviewed_revision_refused(self):
        self.client.note='owner, had 1'
        with self.assertRaisesRegex(ValueError,'already reviewed'):
            m.exact_pending(self.client,self.row,self.old,delay=lambda _:None)

    def test_different_source_owner_and_target_refused(self):
        for field,value in [('owner','other'),('short','different'),('long','different')]:
            c=Client(self.row,self.old)
            setattr(c,field,value)
            with self.assertRaisesRegex(ValueError,'differs'):
                m.exact_pending(c,self.row,self.old,delay=lambda _:None)
        c=Client(self.row,self.old)
        c.row=dict(self.row,original_short='different')
        with self.assertRaisesRegex(ValueError,'differs'):
            m.exact_pending(c,self.row,self.old,delay=lambda _:None)

    def test_ambiguous_duplicates_refused(self):
        c=Client(self.row,self.old)
        c._request=lambda url:(200,'forreview/python3-websockets?1 forreview/python3-websockets?2')
        with self.assertRaisesRegex(ValueError,'one revision'):
            m.exact_pending(c,self.row,self.old,delay=lambda _:None)

    def test_prior_attempt_blocks_retry(self):
        with tempfile.TemporaryDirectory() as tmp:
            j=Path(tmp)/'journal'; j.write_text(json.dumps({'status':'attempt_started'})+'\n')
            with self.assertRaisesRegex(ValueError,'requires reconciliation'):
                m.run(self.client,journal=j,delay=lambda _:None)

    def test_newer_unresolved_owner_attempt_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            j=Path(tmp)/'source.jsonl'
            history=[x for x in m.records(m.SOURCE_JOURNAL)
                     if x.get('package')==m.PACKAGE and x.get('description_id')==m.DESC_ID]
            j.write_text(''.join(json.dumps(x)+'\n' for x in history)
                         +json.dumps({'package':m.PACKAGE,'description_id':m.DESC_ID,
                                      'status':'attempt_started','timestamp':max(x['timestamp'] for x in history)+1})+'\n')
            with self.assertRaisesRegex(ValueError,'Newer owner attempt'):
                m.load_evidence(source_journal=j)

    def test_stale_qa_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            b=Path(tmp)/m.BATCH.name; q=Path(tmp)/m.QA.name
            b.write_bytes(m.BATCH.read_bytes()); report=json.loads(m.QA.read_text())
            report['rows'][0]['candidate_sha256']='stale'; q.write_text(json.dumps(report))
            with self.assertRaisesRegex(ValueError,'five-tool QA changed'):
                m.load_evidence(b,q,m.SOURCE_JOURNAL)


if __name__=='__main__': unittest.main()
