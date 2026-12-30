import unittest
from ddtp_signed_correction_queue import package_priority

class SignedCorrectionPriorityTests(unittest.TestCase):
    def test_inventory_without_rank_uses_current_popcon(self):
        ranks={'cron':19,'base-passwd':34}
        rows=[{'package':'base-passwd'},{'package':'cron'}]
        self.assertEqual(sorted(rows,key=lambda r:package_priority(r,ranks))[0]['package'],'cron')

    def test_missing_rank_falls_back(self):
        self.assertEqual(package_priority({'package':'other','popcon_rank':200},{}),200)
        self.assertEqual(package_priority({'package':'other'},{}),2147483647)

if __name__=='__main__':unittest.main()
