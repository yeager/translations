import unittest

from ddtp_advisory_triage import triage
from ddtp_queue_correct_worker import candidate_sha
from ddtp_revision_selection import already_done


class GuiExpansionRetryTests(unittest.TestCase):
    def setUp(self):
        self.row = dict(package='example', source_sha256='source',
                        original_short='module', candidate_short='modul',
                        original_long='Provides standard GUI functionality.',
                        candidate_long='Tillhandahåller standardfunktioner för grafiska gränssnitt.')
        self.previous = dict(status='package_needs_check', description_id=None,
                             reason='Review gate: example', source_sha256='source',
                             candidate_sha256=candidate_sha(self.row))

    def test_scoped_expansions(self):
        self.assertFalse(triage(self.row)['issues'])
        row = dict(self.row, original_long='A GUI software manager.',
                   candidate_long='En grafisk programhanterare.')
        self.assertFalse(triage(row)['issues'])
        self.assertTrue(triage(dict(self.row, original_long='Provides GUI and API functionality.'))['issues'])

    def test_only_exact_preflight_refusal_is_retried(self):
        latest = {'example': self.previous}
        self.assertFalse(already_done(self.row, latest, {}))
        for change in (dict(status='attempt_started'), dict(description_id=123),
                       dict(source_sha256='other'), dict(candidate_sha256='other'),
                       dict(reason='Source changed')):
            with self.subTest(change=change):
                self.assertTrue(already_done(self.row, {'example': dict(self.previous, **change)}, {}))

    def test_remaining_issue_stays_held(self):
        row = dict(self.row, original_long='Provides API functionality.')
        previous = dict(self.previous, candidate_sha256=candidate_sha(row))
        self.assertTrue(already_done(row, {'example': previous}, {}))

    def test_qt_gui_module_expansion(self):
        row = dict(package='libqt6gui6', original_short='Qt 6 GUI module',
                   candidate_short='Qt 6-modul för grafiska gränssnitt',
                   original_long='The module extends QtCore with GUI functionality.',
                   candidate_long='Modulen utökar QtCore med funktioner för grafiska gränssnitt.')
        self.assertFalse(triage(row)['issues'])
        self.assertTrue(triage(dict(row, package='unrelated'))['issues'])

    def test_negative_gui_expansions_require_negation(self):
        row = dict(self.row, original_long='The module contains core non-GUI functionality.',
                   candidate_long='Modulen innehåller funktioner som inte rör grafiska gränssnitt.')
        self.assertFalse(triage(row)['issues'])
        self.assertTrue(triage(dict(row, candidate_long='Modulen innehåller grafiska gränssnitt.'))['issues'])
        row.update(original_long='Provides little or no support for GUI programming issues.',
                   candidate_long='Ger litet eller inget stöd för programmering av grafiska gränssnitt.')
        self.assertFalse(triage(row)['issues'])
        self.assertTrue(triage(dict(row, candidate_long='Ger stöd för programmering av grafiska gränssnitt.'))['issues'])
