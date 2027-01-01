import unittest

from ddtp_queue_correct_worker import candidate_sha
from ddtp_signed_semantic_worker import exclude_superseded_signed_text


class SupersededSignedTests(unittest.TestCase):
    def test_only_exact_verified_previous_text_is_deferred(self):
        row = dict(package="pkg", source_sha256="source",
                   candidate_short="ny", candidate_long="ny text",
                   signed_previous_sha256="old")
        receipt = dict(status="saved_verified", account="yeager", description_id="42",
                       source_sha256="source", candidate_sha256=candidate_sha(row))
        jobs = [(1, ("release", "pkg", "source", "old"), {}),
                (2, ("release", "pkg", "other", "old"), {}),
                (3, ("release", "pkg", "source", "new"), {})]
        remaining, count = exclude_superseded_signed_text(jobs, {"pkg": receipt}, {"pkg": row})
        self.assertEqual((remaining, count), (jobs[1:], 1))
        receipt["status"] = "saved"
        self.assertEqual(exclude_superseded_signed_text(jobs, {"pkg": receipt}, {"pkg": row}), (jobs, 0))


if __name__ == "__main__":
    unittest.main()
