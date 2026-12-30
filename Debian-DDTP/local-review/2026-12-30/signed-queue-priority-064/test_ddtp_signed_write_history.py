import unittest
from ddtp_signed_write_history import blocks_write

class SignedWriteHistoryTests(unittest.TestCase):
    def test_exact_or_unresolved_write_is_blocked(self):
        rows=[dict(package='pkg',candidate_sha256='old',status='attempt_started')]
        self.assertTrue(blocks_write('pkg','old',rows))
        self.assertTrue(blocks_write('pkg','new',rows))
        rows.append(dict(package='pkg',candidate_sha256='old',status='saved_verified'))
        self.assertTrue(blocks_write('pkg','old',rows))
        self.assertFalse(blocks_write('pkg','new',rows))
        self.assertFalse(blocks_write('other','new',rows))

if __name__=='__main__':unittest.main()
