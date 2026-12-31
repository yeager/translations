import json
import sqlite3
import unittest
from ddtp_flag_source_anomalies import flag
from ddtp_queue_correct_worker import sha


class SourceAnomalyTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.db.execute('CREATE TABLE jobs(package,source,candidate,item,evidence,status,retry)')
        self.item = dict(original_short='Short', original_long=' Long')
        self.source = sha(self.item['original_short'], self.item['original_long'])
        self.db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?)',
                        ('example',self.source,'c',json.dumps(self.item),'{}','local_compared',0))

    def tearDown(self):
        self.db.close()

    def test_flag_is_revision_bound_and_idempotent(self):
        self.assertEqual(flag(self.db,{('example','other'):'reason'}),0)
        anomalies={('example',self.source):'reason'}
        self.assertEqual(flag(self.db,anomalies),1)
        self.assertEqual(flag(self.db,anomalies),0)
        status,evidence=self.db.execute('SELECT status,evidence FROM jobs').fetchone()
        self.assertEqual(status,'manual_required')
        self.assertEqual(json.loads(evidence)['source_anomaly']['reason'],'reason')


if __name__ == '__main__':
    unittest.main()
