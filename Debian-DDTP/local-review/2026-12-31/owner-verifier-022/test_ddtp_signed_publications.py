import unittest
import json
import tempfile
from pathlib import Path
from ddtp_human_review import digest
from ddtp_verify_signed_publications import apply_owner_corrections, classify, text_key


class SignedPublicationTests(unittest.TestCase):
    def test_owner_edit_requires_matching_readback(self):
        source = digest('source', 'description')
        old = digest('gammal', 'text')
        new = digest('ny', 'text')
        row = dict(package='example', original_short='source', original_long='description',
                   source_sha256=source, candidate_short='ny', candidate_long='text')
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            batch = root / 'DDTP-example-source-correction-001.json'
            batch.write_text(json.dumps([row]))
            journal = batch.with_name(batch.stem + '-submissions.jsonl')
            receipt = dict(package='example', source_sha256=source,
                           candidate_sha256=new, account='yeager', status='attempt_started')
            journal.write_text(json.dumps(receipt) + '\n')
            rows = {('example', source, old): {}}
            apply_owner_corrections(root, rows)
            self.assertIn(('example', source, old), rows)
            receipt['status'] = 'saved_verified'
            journal.write_text(json.dumps(receipt) + '\n')
            apply_owner_corrections(root, rows)
            self.assertNotIn(('example', source, old), rows)
            self.assertIn(('example', source, new), rows)

    def test_exact_requires_matching_source_id(self):
        target = text_key('kort', ' Ett stycke.\n .\n Nästa.')
        self.assertEqual(classify({'a'}, {'b': {target}}, target)[0], 'signed_no_swedish')
        self.assertEqual(classify({'a'}, {'a': {target}}, target)[0], 'signed_exact')

    def test_different_text_and_missing_source(self):
        self.assertEqual(classify({'a'}, {'a': {text_key('annan', 'text')}},
                                  text_key('kort', 'text'))[0], 'signed_other_translation')
        self.assertEqual(classify(set(), {}, text_key('kort', 'text'))[0],
                         'source_not_in_signed_english')

    def test_wrapping_is_ignored_but_paragraphs_are_preserved(self):
        self.assertEqual(text_key('kort', ' Ett\n stycke.'), text_key('kort', 'Ett stycke.'))
        self.assertNotEqual(text_key('kort', 'Ett.\n .\n Två.'), text_key('kort', 'Ett. Två.'))


if __name__ == '__main__':
    unittest.main()
