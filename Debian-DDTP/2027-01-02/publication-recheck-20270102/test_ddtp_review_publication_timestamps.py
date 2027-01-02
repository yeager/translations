import json
import tempfile
import unittest
from pathlib import Path

from ddtp_check_signed_live_publication import due_receipts, review_timestamps


class ReviewTimestampTest(unittest.TestCase):
    def test_final_ordered_publication_forces_fresh_public_check(self):
        key = ('example', 'source', 'candidate')
        base = dict(package=key[0], source_sha256=key[1], candidate_sha256=key[2],
                    owner='yeager')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/'DDTP-documented-malin-reviews.jsonl').write_text(json.dumps(
                dict(base, account='malin', status='reviewed', review_count_before=0,
                     review_count_after=1, timestamp=20))+'\n')
            (root/'DDTP-assistent-ordered-reviews-001.jsonl').write_text('\n'.join(
                json.dumps(r) for r in [
                    dict(base, account='axel', status='reviewed', review_count_before=1,
                         review_count_after=2, timestamp=30),
                    dict(base, account='alma', status='published', review_count_before=2,
                         timestamp=40),
                    dict(base, account='alma', status='attempt_started', timestamp=50)
                ])+'\n')
            reviews = review_timestamps(root)
            self.assertEqual(reviews[key], 40)
            receipt = dict(description_id=1, timestamp=10)
            latest = {(*key, 1): dict(status='not_public_exact', timestamp=35)}
            self.assertEqual(due_receipts({key: receipt}, {}, latest, 45, reviews),
                             [(key, receipt)])
