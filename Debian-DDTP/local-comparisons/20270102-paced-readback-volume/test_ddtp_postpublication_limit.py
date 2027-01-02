import os
import unittest
from unittest.mock import patch
from ddtp_postpublication_readback import readback_limit


class ReadbackLimitTests(unittest.TestCase):
    def test_default_and_configured_limits(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(readback_limit(), 10)
        with patch.dict(os.environ, {'DDTP_PUBLIC_READBACK_LIMIT': '20'}):
            self.assertEqual(readback_limit(), 20)

    def test_invalid_limits(self):
        for value in ('0', '31', 'invalid'):
            with patch.dict(os.environ, {'DDTP_PUBLIC_READBACK_LIMIT': value}):
                with self.assertRaises(ValueError):
                    readback_limit()
