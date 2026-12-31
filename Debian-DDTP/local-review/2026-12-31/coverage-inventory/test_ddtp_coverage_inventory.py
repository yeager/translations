import unittest
from ddtp_coverage_inventory import inventory

class CoverageTests(unittest.TestCase):
    def test_duplicates_and_priority(self):
        summary, rows = inventory([('a','x'),('a','y'),('b','z'),('c','q'),('d','r')],
                                  {'b'}, {'c','b'}, {('x','a'):8,('y','a'):2})
        self.assertEqual(summary['english_unique'],4)
        self.assertEqual(summary['missing_with_local_preparation'],1)
        self.assertEqual([r['package'] for r in rows],['y','r'])
        self.assertIsNone(rows[1]['popcon_rank'])

if __name__ == '__main__': unittest.main()
