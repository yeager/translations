import unittest

from ddtp_local_workbench import collapse
from ddtp_queue_correct_worker import sha
from ddtp_recover_fallback_lists import recover, recover_signed_rows
from ddtp_structure_gate import structure_issues


def row(source, candidate):
    short = 'Example tools'
    return dict(package='example', original_short=short, original_long=source,
                source_sha256=sha(short, source), local_short='Exempelverktyg',
                local_paragraphs=[candidate])


class RecoverListTests(unittest.TestCase):
    def test_exact_list_preserves_every_token(self):
        source = ' Tools include:\n  * alpha command\n  * beta command'
        candidate = 'Verktygen är: * kommandot alpha * kommandot beta'
        result = recover(row(source, candidate))
        self.assertIsNotNone(result)
        self.assertEqual(collapse(result['structured_candidate_long']), collapse(candidate))
        self.assertEqual(structure_issues(source, result['structured_candidate_long']), [])
        self.assertFalse(result['language_checked'])
        self.assertFalse(result['second_pass_checked'])

    def test_pipeline_retains_unrecoverable_and_never_approves(self):
        good = row(' Tools include:\n  * alpha command\n  * beta command',
                   'Verktygen är: * kommandot alpha * kommandot beta')
        bad = row(' Tools:\n  * alpha', 'Verktyg: alfa')
        repaired, unchanged = list(recover_signed_rows([good, bad]))
        from ddtp_offline_review import structured_target
        self.assertIsNotNone(structured_target(repaired))
        self.assertFalse(repaired['language_checked'])
        self.assertFalse(repaired['second_pass_checked'])
        self.assertEqual(unchanged, bad)
        self.assertNotIn('structured_candidate_long', good)

    def test_missing_marker_rejected(self):
        self.assertIsNone(recover(row(' Tools:\n  * alpha\n  * beta',
                                      'Verktyg: * alfa och beta')))

    def test_extra_marker_rejected(self):
        self.assertIsNone(recover(row(' Tools:\n  * alpha',
                                      'Verktyg: * alfa * beta')))

    def test_changed_marker_rejected(self):
        self.assertIsNone(recover(row(' Tools:\n  * alpha',
                                      'Verktyg: - alfa')))

    def test_stale_source_hash_rejected(self):
        item = row(' Tools:\n  * alpha', 'Verktyg: * alfa')
        item['source_sha256'] = '0' * 64
        self.assertIsNone(recover(item))

    def test_ambiguous_first_line_rejected(self):
        self.assertIsNone(recover(row(' * alpha\n * beta', '* alfa * beta')))


if __name__ == '__main__':
    unittest.main()
