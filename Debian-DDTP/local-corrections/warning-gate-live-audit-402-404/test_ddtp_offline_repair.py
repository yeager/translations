import json
import sqlite3
import unittest
from unittest.mock import patch

import ddtp_offline_repair as repair
from ddtp_queue_correct_worker import sha,candidate_sha


class RepairTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE jobs(package,source,candidate,rank,release,item,status,evidence,retry DEFAULT 0, PRIMARY KEY(package,source,candidate))')
        self.item=dict(package='example',popcon_rank=1,original_short='A tool',
                       original_long=' A useful tool.',candidate_short='Ett verktyg',
                       candidate_long=' Ett dåligt verktyg.')
        self.row=('example',sha(self.item['original_short'],self.item['original_long']),
                  candidate_sha(self.item),self.item)
        self.db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?,?)',
                        (*self.row[:3],1,'release',json.dumps(self.item),'needs_check','{}',0))
        self.db.commit()

    def test_repair_returns_to_full_qa(self):
        with patch.object(repair,'source_held',return_value=False), \
             patch.object(repair,'requires_scope_review',return_value=False), \
             patch.object(repair,'source_list_markers',return_value=False), \
             patch.object(repair,'propose',return_value=['Ett verktyg','Ett användbart verktyg.']), \
             patch.object(repair,'triage',return_value={'issues':[]}), \
             patch.object(repair,'surface_issues',return_value=[]):
            self.assertEqual(repair.repair(self.db,self.row),'qa_pending')
        self.assertEqual(dict(self.db.execute('SELECT status,count(*) FROM jobs GROUP BY status')),
                         {'qa_pending':1,'superseded':1})

    def test_existing_review_prevents_duplicate_repair(self):
        self.db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?,?)',
                        ('example',self.row[1],'reviewed',1,'release',
                         json.dumps(self.item),'assistant_compared','{}',0))
        with patch.object(repair,'propose') as propose:
            self.assertEqual(repair.repair(self.db,self.row),'superseded')
            propose.assert_not_called()
        self.assertEqual(self.db.execute("SELECT status FROM jobs WHERE candidate=?",
                                        (self.row[2],)).fetchone()[0],'superseded')

    def test_unchanged_repair_requires_manual_review(self):
        with patch.object(repair,'source_held',return_value=False), \
             patch.object(repair,'requires_scope_review',return_value=False), \
             patch.object(repair,'source_list_markers',return_value=False), \
             patch.object(repair,'propose',return_value=['Ett verktyg','Ett dåligt verktyg.']):
            self.assertEqual(repair.repair(self.db,self.row),'manual_required')
        self.assertEqual(self.db.execute('SELECT status FROM jobs').fetchone()[0],'manual_required')

    def test_long_list_repair_preserves_literal_name(self):
        item=dict(original_short='Tools',candidate_short='Verktyg',
                  original_long=' first -- First tool\n .\n second -- Second tool',
                  candidate_long=' first – Första verktyget\n .\n fel – Fel verktyg')
        evidence=dict(reason='Chunk requires correction',part=0,
                      result=[dict(index=2,verdict='incorrect',reason='Wrong name')])
        with patch.object(repair,'propose_pairs',return_value=['fel – Andra verktyget']):
            result=repair.repair_chunk(item,evidence)
        self.assertIn('second -- Andra verktyget',result['candidate_long'])
        self.assertIn('first – Första verktyget',result['candidate_long'])
        self.assertFalse(result['language_checked'])

    def test_identifier_repair_does_not_translate_package_name(self):
        item=dict(original_long=' combofont -- Add fonts',
                  candidate_long=' commofont – Lägg till teckensnitt')
        result=repair.restore_list_identifiers(item)
        self.assertIn('combofont -- Lägg till',result['candidate_long'])

    def test_only_unchanged_complete_chunks_are_reused(self):
        from ddtp_offline_chunks import chunks
        before=dict(original_short='A',candidate_short='B',
                    original_long=' '+'a'*1700+'\n .\n '+'c'*1700,
                    candidate_long=' '+'b'*1700+'\n .\n '+'d'*1700)
        after=dict(before,candidate_long=before['candidate_long'].replace('d'*1700,'e'*1700))
        groups=chunks(before)
        self.db.execute('CREATE TABLE comparison_chunks(package,source,candidate,pass,part,result, PRIMARY KEY(package,source,candidate,pass,part))')
        for i,g in enumerate(groups[:2]):
            result=[dict(index=j,verdict='equivalent',reason='Meaning matches') for j in range(len(g))]
            self.db.execute('INSERT INTO comparison_chunks VALUES(?,?,?,?,?,?)',
                            ('p','s','old',0,i,json.dumps(result)))
        repair.reuse_unchanged_chunks(self.db,'p','s','old','new',before,after)
        self.assertEqual(self.db.execute("SELECT part FROM comparison_chunks WHERE candidate='new'").fetchall(),[(0,)])


if __name__=='__main__':unittest.main()
