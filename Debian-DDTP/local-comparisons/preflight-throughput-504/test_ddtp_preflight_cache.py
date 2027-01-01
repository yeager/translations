import hashlib
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import ddtp_preflight_cache as cache
import ddtp_write_gate as gate

class SpeedTests(unittest.TestCase):
    def test_cache_is_source_bound_and_expires(self):
        with tempfile.TemporaryDirectory() as td, patch.object(cache,'DB',Path(td)/'cache.db'):
            row=dict(package='example',original_short='short',original_long='long',
                     source_sha256=hashlib.sha256(b'short\nlong').hexdigest())
            cache.put(row,42,False,now=1000)
            self.assertEqual(cache.get(row,now=1001),(42,False))
            self.assertIsNone(cache.get(row,now=1000+cache.TTL))
            self.assertIsNone(cache.get(dict(row,description_id=43),now=1001))
            with self.assertRaises(ValueError):cache.get(dict(row,original_long='changed'),now=1001)

    def test_policy_floor_and_error_cooldown(self):
        with tempfile.TemporaryDirectory() as td, patch.object(gate,'STATE',Path(td)/'last-write'):
            Path(td,'write-policy.json').write_text('{"min_interval":5}')
            self.assertEqual(gate.policy_interval(),5)
            self.assertEqual(gate.paced_write(lambda:(503,'busy'))[0],503)
            self.assertTrue(Path(td,'write-cooldown-until').exists())
            with self.assertRaises(ValueError):
                with gate.write_gate(4):pass

if __name__=='__main__':unittest.main()
