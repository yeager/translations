import unittest

from ddtp_workbench_semantic_stage import comparison_metadata


class ComparisonMetadataTests(unittest.TestCase):
    def test_manual_comparison_is_not_an_independent_review(self):
        result = comparison_metadata({'manual_note': 'Compared source and draft.'})
        self.assertEqual(result['local_comparison_passes'], 1)
        self.assertFalse(result['second_pass_checked'])
        self.assertFalse(result['independent_account_review'])

    def test_two_complete_local_passes(self):
        segments = [dict(index=i, verdict='equivalent', reason='Compared') for i in range(2)]
        entry = dict(status='compared', item=dict(original_short='Example',
                     original_long='A description.', candidate_short='Exempel',
                     candidate_long='En beskrivning.'),
                     first=segments, second=segments)
        self.assertTrue(comparison_metadata(entry)['second_pass_checked'])
        self.assertFalse(comparison_metadata(entry)['independent_account_review'])
        entry['second'] = segments[:1]
        self.assertFalse(comparison_metadata(entry)['second_pass_checked'])


if __name__ == '__main__':
    unittest.main()
