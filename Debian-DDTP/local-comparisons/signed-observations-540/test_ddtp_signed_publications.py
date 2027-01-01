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

    def test_observed_only_in_explicit_archive_check(self):
        from unittest.mock import patch
        from ddtp_verify_signed_publications import saved_rows
        row = dict(package='example', original_short='Library', original_long='A library',
                   candidate_short='Bibliotek', candidate_long='Ett bibliotek',
                   source_sha256=digest('Library', 'A library'))
        receipt = dict(package='example', status='observed_live_verified', account='yeager',
                       owner_after='yeager', readback_at=12, description_id=8,
                       source_sha256=row['source_sha256'], candidate_sha256=digest('Bibliotek','Ett bibliotek'))
        with tempfile.TemporaryDirectory() as d, patch(
                'ddtp_current_submitted_revisions.current_submitted_index',
                return_value=({'example': receipt}, {'example': row})):
            self.assertFalse(saved_rows(Path(d)))
            self.assertEqual(len(saved_rows(Path(d), include_observed=True)), 1)
            for field in ('owner_after', 'account', 'readback_at', 'description_id', 'candidate_sha256', 'source_sha256'):
                value = receipt.pop(field)
                self.assertFalse(saved_rows(Path(d), include_observed=True))
                receipt[field] = value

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
