import unittest
from ddtp_signed_correction_queue import unavailable_recently
from ddtp_queue_correct_worker import candidate_sha

class AvailabilityTests(unittest.TestCase):
    def test_exact_recent_evidence_only(self):
        row = dict(package='example',source_sha256='src',signed_previous_sha256='old',
                   release_sha256='release',candidate_short='kort',candidate_long='text')
        evidence = dict(row,state='no_live_description_ids',read_only=True,
                        candidate_sha256=candidate_sha(row),checked_at=100)
        self.assertTrue(unavailable_recently(row,evidence,101))
        self.assertFalse(unavailable_recently(row,evidence,86500))
        self.assertFalse(unavailable_recently(row,evidence,99))
        self.assertFalse(unavailable_recently(dict(row,candidate_long='ändrad'),evidence,101))
        self.assertFalse(unavailable_recently(row,dict(evidence,state='requires_source_check'),101))

if __name__ == '__main__':
    unittest.main()
