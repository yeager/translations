import unittest
from ddtp_process_separate_reviews import eligible_batch_name


class DiscoveryTests(unittest.TestCase):
    def test_only_new_named_batches(self):
        self.assertTrue(eligible_batch_name("DDTP-parent-reviewed-420.json"))
        self.assertTrue(eligible_batch_name("DDTP-parent-reviewed-999.json"))
        self.assertTrue(eligible_batch_name("DDTP-parent-reviewed-1000.json"))
        for name in ("DDTP-parent-reviewed-419.json", "../DDTP-parent-reviewed-420.json",
                     "DDTP-parent-reviewed-420-alla-granskningar.json", ""):
            self.assertFalse(eligible_batch_name(name))


if __name__ == "__main__":
    unittest.main()
