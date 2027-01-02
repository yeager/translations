import unittest

from ddtp_ordered_model_worker import deferred_comparisons


class SharedLiveDeferralTests(unittest.TestCase):
    def test_live_mismatch_shared_but_model_failure_is_account_specific(self):
        base = dict(package="example", source_sha256="source",
                    candidate_sha256="candidate", timestamp=100, account="malin")
        live = dict(base, error="Live revision changed")
        model = dict(base, package="other", error="incomplete model response")
        self.assertEqual(deferred_comparisons([live, model], "axel", 200),
                         {("example", "source", "candidate")})
        self.assertEqual(len(deferred_comparisons([live, model], "malin", 200)), 2)

    def test_expired_and_future_errors_do_not_block(self):
        rows = [dict(account="malin", error="Live revision changed", timestamp=t)
                for t in (0, 5000)]
        self.assertFalse(deferred_comparisons(rows, "alma", 4000))

    def test_old_context_errors_do_not_block(self):
        row = dict(account="malin", error="context exceeded", timestamp=100)
        self.assertFalse(deferred_comparisons([row], "malin", 200))
        self.assertTrue(deferred_comparisons([dict(row, chunk_version=1)], "malin", 200))


if __name__ == "__main__":
    unittest.main()
