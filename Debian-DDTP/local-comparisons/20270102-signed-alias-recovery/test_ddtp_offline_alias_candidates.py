import hashlib
import unittest
from ddtp_offline_alias_candidates import candidates


class AliasCandidatesTest(unittest.TestCase):
    def setUp(self):
        self.short = 'example tool'
        self.long = ' This tool helps users.'
        self.md5 = hashlib.md5((self.short+'\n'+self.long+'\n').encode()).hexdigest()
        self.refs = {(self.md5, 'original'): (
            dict(original_short=self.short, original_paragraphs=['This tool helps users.']),
            dict(candidate_short='exempelverktyg', candidate_paragraphs=['Verktyget hjälper användare.']))}
        self.records = [(self.md5, 'alias', ['Description-en: '+self.short, self.long]),
                        (self.md5, 'other', ['Description-en: '+self.short, self.long])]
        self.ranks = [('alias', 2, self.md5), ('other', 1, self.md5)]

    def test_exact_source_one_highest_priority_without_review(self):
        rows = list(candidates(self.refs, self.records, self.ranks, set()))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['package'], 'other')
        self.assertFalse(rows[0]['language_checked'])
        self.assertFalse(rows[0]['second_pass_checked'])
        self.assertIsNone(rows[0]['description_id'])

    def test_excluded_and_changed_source_rejected(self):
        self.assertEqual(list(candidates(self.refs,self.records,self.ranks,{self.md5})), [])
        changed = [(self.md5,'alias',['Description-en: '+self.short,' Changed text.'])]
        self.assertEqual(list(candidates(self.refs,changed,self.ranks,set())), [])

    def test_rank_and_package_must_match_signed_record(self):
        self.assertEqual(list(candidates(self.refs,self.records,[('unrelated',1,self.md5)],set())), [])
