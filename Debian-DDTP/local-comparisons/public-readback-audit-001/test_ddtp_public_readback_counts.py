import unittest
from ddtp_verified_completion import public_readback_counts


class PublicReadbackCountsTests(unittest.TestCase):
    def test_exact_release_revision_and_time_required(self):
        signed = [dict(package='p', source_sha256='s', candidate_sha256='c',
                       status='signed_exact', description_md5=['m'])]
        readback = dict(signed[0], status='exact_public', release_sha256='h',
                        description_id=1, checked_at=20)
        counts = public_readback_counts(signed, signed, [readback, readback], 'h', 10)
        self.assertEqual(counts['signed_with_public_readback'], 1)
        for change in (dict(status='public_not_exact'), dict(release_sha256='old'),
                       dict(checked_at=1), dict(description_md5=['other']),
                       dict(candidate_sha256='other')):
            counts = public_readback_counts(signed, signed, [dict(readback, **change)], 'h', 10)
            self.assertEqual(counts['signed_with_public_readback'], 0)


if __name__ == '__main__':
    unittest.main()
