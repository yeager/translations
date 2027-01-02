import unittest
from ddtp_local_translate import supported_source, retryable_translation_failure

class SegmentedSourceTest(unittest.TestCase):
    def test_long_paragraph_lists_preserved(self):
        source = ['short'] + ['paragraph'] * 55
        self.assertTrue(supported_source(source))
        failure = dict(status='needs_check', reason='oversized source requires segmented review')
        self.assertTrue(retryable_translation_failure(failure, source))
        self.assertFalse(retryable_translation_failure(dict(failure, segmented_source_retry=True), source))
    def test_very_large_sources_stay_held(self):
        self.assertFalse(supported_source(['x' * 24001]))
        self.assertFalse(supported_source(['x'] * 129))
        self.assertFalse(retryable_translation_failure(
            dict(status='needs_check', reason='oversized source requires segmented review'), ['x' * 24001]))

if __name__ == '__main__':
    unittest.main()
