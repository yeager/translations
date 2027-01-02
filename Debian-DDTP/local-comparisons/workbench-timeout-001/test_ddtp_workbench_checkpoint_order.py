import threading
import unittest
from unittest.mock import patch
from ddtp_workbench_semantic_stage import persist_comparisons

class CheckpointOrderTests(unittest.TestCase):
    def test_fast_group_is_persisted_before_slow_group_finishes(self):
        slow_release=threading.Event()
        fast_done=threading.Event()
        persisted=[]
        def runner(group):
            if group=='slow':
                self.assertTrue(slow_release.wait(2))
            else:
                fast_done.set()
            return [dict(package=group,status='compared')]
        def append(entry):
            persisted.append(entry['package'])
            if entry['package']=='fast':slow_release.set()
        with patch('ddtp_workbench_semantic_stage.append',side_effect=append):
            persist_comparisons(['slow','fast'],2,runner)
        self.assertTrue(fast_done.is_set())
        self.assertEqual(persisted,['fast','slow'])

if __name__=='__main__':unittest.main()
