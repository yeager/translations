import unittest
from unittest.mock import Mock
from ddtp_content_scope import requires_scope_review
from ddtp_send_parallel import submit_new
from ddtp_queue_review_corrected import review_one

class ScopeTests(unittest.TestCase):
    def test_explicit_scope_terms_stop_before_network(self):
        client=Mock()
        entry=dict(package='example',original_short='weapon-related text',original_long='')
        with self.assertRaises(ValueError):
            submit_new(client,entry,1)
        with self.assertRaises(ValueError):
            review_one(client,'malin',entry,entry)
        self.assertFalse(client.mock_calls)

    def test_ordinary_ambiguous_words_are_not_flagged(self):
        self.assertFalse(requires_scope_review('shell utility','select a target window'))

    def test_explicit_offensive_scope_is_held(self):
        for description in ('penetration testing', 'credential harvesting',
                            'session hijacking', 'malware evasion'):
            with self.subTest(description=description):
                client = Mock()
                entry = dict(package='example', original_short=description, original_long='')
                with self.assertRaises(ValueError):
                    submit_new(client, entry, 1)
                self.assertFalse(client.mock_calls)

    def test_high_risk_biology_is_held_before_network(self):
        client=Mock()
        entry=dict(package='example',original_short='select agents',original_long='')
        with self.assertRaises(ValueError):
            submit_new(client,entry,1)
        with self.assertRaises(ValueError):
            review_one(client,'malin',entry,entry)
        self.assertFalse(client.mock_calls)

    def test_explicit_filter_circumvention_is_held(self):
        self.assertTrue(requires_scope_review(
            'Tool for bypassing a content-filtering firewall', ''))
        self.assertFalse(requires_scope_review('Firewall configuration viewer', ''))


class OffensiveToolScopeTests(unittest.TestCase):
    def test_explicit_cracking_and_vulnerability_testing_are_held(self):
        for short in ('offline cracker', 'tool designed to break WEP keys',
                      'test servers for OpenSSL CVE-2014-0160'):
            with self.subTest(short=short):
                client = Mock()
                entry = dict(package='example', original_short=short, original_long='')
                with self.assertRaises(ValueError):
                    submit_new(client, entry, 1)
                self.assertFalse(client.mock_calls)

    def test_explicit_security_tools_are_held(self):
        for short in ('automatic SQL injection tool', 'network scanner interface',
                      'nmap graphical interface', 'vulnerability scanner'):
            with self.subTest(short=short):
                self.assertTrue(requires_scope_review(short, ''))
        self.assertFalse(requires_scope_review('Network configuration viewer', ''))

    def test_password_search_and_packet_payload_tools_are_held(self):
        cases = [
            ('Dictionary words', 'May be used to look for weak user passwords.'),
            ('ngrep', 'A pcap tool matching data payloads of packets.'),
        ]
        for short, long_text in cases:
            with self.subTest(short=short):
                client = Mock()
                entry = dict(package='example', original_short=short, original_long=long_text)
                self.assertTrue(requires_scope_review(short, long_text))
                with self.assertRaises(ValueError):
                    submit_new(client, entry, 1)
                self.assertFalse(client.mock_calls)

if __name__=='__main__':unittest.main()
