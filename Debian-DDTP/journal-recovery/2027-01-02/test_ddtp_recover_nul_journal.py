import hashlib
import unittest
from ddtp_recover_nul_journal import recover


class RecoveryTest(unittest.TestCase):
    def test_removes_only_nuls(self):
        data = b'{"a":1}\n' + b'\x00' * 3 + b'{"b":2}\n'
        digest = hashlib.sha256(data).hexdigest()
        self.assertEqual(recover(data, digest, 3), b'{"a":1}\n{"b":2}\n')
        with self.assertRaises(ValueError):
            recover(data, digest, 2)
        with self.assertRaises(ValueError):
            recover(data, "wrong", 3)
