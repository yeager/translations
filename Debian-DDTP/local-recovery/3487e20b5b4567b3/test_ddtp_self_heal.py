import unittest
from unittest.mock import patch
import subprocess
import ddtp_self_heal as heal

class RecoveryTests(unittest.TestCase):
    def test_parse_multiple_units(self):
        data = 'Id=a.service\nActiveState=failed\nResult=timeout\n\nId=b.service\nActiveState=activating\nResult=success\n'
        props = heal.parse_units(data)
        self.assertEqual(props['a.service']['Result'], 'timeout')
        self.assertEqual(props['b.service']['ActiveState'], 'activating')

    def test_bus_timeout_is_reported(self):
        with patch.object(heal.subprocess, 'run', side_effect=subprocess.TimeoutExpired('systemctl', 12)):
            self.assertNotEqual(heal.systemctl('show', 'a.service').returncode, 0)

    def test_recovery_excludes_account_writers(self):
        self.assertTrue(all('review@' not in unit and 'submit' not in unit and 'apply@' not in unit
                            for unit in heal.UNITS))

if __name__ == '__main__':
    unittest.main()
