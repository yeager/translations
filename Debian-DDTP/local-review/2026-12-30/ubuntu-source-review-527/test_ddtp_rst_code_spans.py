import unittest
from ddtp_advisory_triage import PATTERNS

class RstCodeSpanTests(unittest.TestCase):
    def test_double_backticks_do_not_capture_surrounding_prose(self):
        text = 'See `RFC 9000`_. ``aioquic`` is tested with `QUIC implementations`_.'
        self.assertEqual(PATTERNS['code'].findall(text), ['RFC 9000', 'QUIC implementations'])

    def test_single_backticks_still_preserve_identifiers(self):
        self.assertEqual(PATTERNS['code'].findall('Use `foo` and `bar`.'), ['foo', 'bar'])

if __name__ == '__main__':
    unittest.main()
