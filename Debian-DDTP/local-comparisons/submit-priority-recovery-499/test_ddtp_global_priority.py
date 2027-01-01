import unittest
from ddtp_submit_yeager_reviewed_archive import priority_window

class GlobalPriorityTests(unittest.TestCase):
    def test_interleaved_batches(self):
        rows=[dict(package='c',popcon_rank=30),dict(package='a',popcon_rank=10),
              dict(package='b',popcon_rank=20)]
        self.assertEqual([r['package'] for r in priority_window(rows,set(),10,[15])],['a'])
        self.assertEqual([r['package'] for r in priority_window(rows,{'a'},10,[25])],['b'])
        self.assertEqual([r['package'] for r in priority_window(rows,{'a','b'},10,[])],['c'])

    def test_limit_and_unknown_rank(self):
        rows=[dict(package='unknown'),dict(package='known',popcon_rank=2)]
        self.assertEqual([r['package'] for r in priority_window(rows,set(),1,[5])],['known'])
        self.assertEqual(priority_window(rows,{'known'},10,[5]),[])

if __name__=='__main__':unittest.main()
