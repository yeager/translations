import json
import unittest
from unittest.mock import patch
from ddtp_import_live_semantic import same_display_source, eligible_imports
from ddtp_queue_correct_worker import sha, candidate_sha

def pair():
    snap=dict(package='p',owner='yeager',original_short='English',original_long='First\n second.',
              candidate_short='Svenska',candidate_long='Första\n andra.')
    snap['source_sha256']=sha(snap['original_short'],snap['original_long'])
    saved=dict(snap,original_long=' '+snap['original_long'])
    saved['source_sha256']=sha(saved['original_short'],saved['original_long'])
    return saved,snap

class DisplaySourceTests(unittest.TestCase):
    def test_only_one_leading_space_is_normalized(self):
        saved,snap=pair()
        self.assertTrue(same_display_source(saved,snap))
        self.assertFalse(same_display_source(dict(saved,original_long='  '+snap['original_long']),snap))
        self.assertFalse(same_display_source(dict(saved,original_long=' First second.'),snap))
        self.assertFalse(same_display_source(dict(saved,original_long=' Different'),snap))

    def test_import_retains_both_hashes_and_rejects_stale_or_changed_candidate(self):
        saved,snap=pair();candidate=candidate_sha(saved)
        evidence=dict(snapshot=snap,qa={},revision='rev',model='qwen3-local',
            source_sha256=snap['source_sha256'],candidate_sha256=candidate,
            first=[{'index':0,'verdict':'equivalent','reason':'English / Svenska'}],
            second=[{'index':0,'verdict':'equivalent','reason':'First / Första'}],checked_at=200)
        comparison=('rev','p',200,'equivalent',json.dumps(evidence))
        with patch('ddtp_import_live_semantic.eligible',return_value=True),patch('ddtp_import_live_semantic.valid_parts',return_value=True):
            rows=list(eligible_imports({'p':{'timestamp':100}},{'p':saved},[comparison],
                {'p':('rev',200)},set(),set(),now=201))
            self.assertEqual(len(rows),1)
            self.assertEqual(rows[0]['source_sha256'],saved['source_sha256'])
            self.assertEqual(rows[0]['live_source_sha256'],snap['source_sha256'])
            self.assertEqual(list(eligible_imports({'p':{'timestamp':100}},{'p':saved},[comparison],
                {'p':('rev',200)},set(),set(),now=200000)),[])
            changed=dict(saved,candidate_short='Annat')
            self.assertEqual(list(eligible_imports({'p':{'timestamp':100}},{'p':changed},[comparison],
                {'p':('rev',200)},set(),set(),now=201)),[])

if __name__=='__main__':unittest.main()
