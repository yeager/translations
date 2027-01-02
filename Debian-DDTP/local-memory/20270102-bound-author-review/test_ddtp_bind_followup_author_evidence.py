import json
import tempfile
import unittest
from pathlib import Path
from ddtp_bind_followup_author_evidence import normalize_author, digest


class FollowupAuthorEvidenceTests(unittest.TestCase):
    def fixture(self, root):
        batch = root / 'batch.json'
        batch.write_text('[{}]')
        qa = root / 'batch-alla-granskningar.json'
        qa.write_text('{}')
        common = dict(batch=batch.name, batch_sha256=digest(batch), qa_report=qa.name,
                      qa_sha256=digest(qa), signed_source_verified=True)
        author = dict(common, reviewer='assistant-author-semantic-review', rows=[
            dict(package='example', source_sha256='s', candidate_sha256='c',
                 finding='semantically_equivalent', segments=[dict(note='Source detail retained.')]),
            dict(package='held', source_sha256='s2', candidate_sha256='c2',
                 finding='needs_revision', segments=[dict(note='Missing detail.')])])
        (root / 'batch-author.json').write_text(json.dumps(author))
        review = root / 'review.json'
        review.write_text(json.dumps(common))
        return review, qa

    def test_normalization_preserves_evidence_and_excludes_holds(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            review, _ = self.fixture(root)
            result = normalize_author(root, review)
            self.assertEqual(set(result), {'example'})
            path, row = result['example']
            original = path.read_bytes()
            self.assertEqual(row['note'], 'Source detail retained.')
            normalize_author(root, review)
            self.assertEqual(path.read_bytes(), original)

    def test_changed_qa_and_path_traversal_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            review, qa = self.fixture(root)
            qa.write_text('changed')
            self.assertEqual(normalize_author(root, review), {})
            review.write_text(json.dumps(dict(batch='../batch.json', qa_report=qa.name)))
            self.assertEqual(normalize_author(root, review), {})


if __name__ == '__main__':
    unittest.main()
