import unittest

from ddtp_malin_model_worker import complete_equivalent


class MalinCompleteComparisonTest(unittest.TestCase):
    def setUp(self):
        self.row = dict(original_short='Short', original_long='First\n .\nSecond',
                        candidate_short='Kort', candidate_long='Första\n .\nAndra')
        self.parts = [dict(index=i, verdict='equivalent', reason='Meaning preserved')
                      for i in range(3)]

    def test_requires_all_indexed_reasons(self):
        self.assertTrue(complete_equivalent(self.row, self.parts))
        for parts in (None, [], self.parts[:2], list(reversed(self.parts)),
                      [*self.parts[:2], dict(self.parts[2], reason='')],
                      [*self.parts[:2], dict(self.parts[2], verdict='needs_check')],
                      [*self.parts[:2], dict(self.parts[2], reason='不相同')]):
            self.assertFalse(complete_equivalent(self.row, parts))
