import unittest

from ddtp_alla_granskningar import surface_validation_error
from ddtp_offline_review import qa_row_usable
from ddtp_queue_correct_worker import sha


class SurfaceQaTest(unittest.TestCase):
    def test_overlong_line_is_reported_without_claiming_review(self):
        entry = dict(package='example', original_short='A simple tool',
                     original_long=' A useful program.',
                     candidate_short='Ett enkelt verktyg',
                     candidate_long=' Ett användbart program. ' + 'x'*81,
                     language_checked=False)
        entry['source_sha256'] = sha(entry['original_short'], entry['original_long'])
        error = surface_validation_error(entry)
        self.assertIn('overlong text line', error)
        self.assertFalse(entry['language_checked'])

    def test_surface_error_blocks_local_qa(self):
        report = dict(all_five_reports_current=True, source_sha256='s',
                      candidate_sha256='c', surface_validation_error='overlong text line')
        self.assertFalse(qa_row_usable(report, 's', 'c'))
