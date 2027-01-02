import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from ddtp_publish_offline_qa import scan_evidence


@unittest.skipUnless(shutil.which("gitleaks"), "gitleaks unavailable")
class OfflineQAGitleaksTest(unittest.TestCase):
    def test_only_known_version_in_known_report_is_normalized(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / "batch-4fdf9cdbe5b1d6d304a9" / "batch-4fdf9cdbe5b1d6d304a9.sprakcheck.jsonl"
            report.parent.mkdir()
            key = ''.join(('api', '_key'))
            original = f'{key} = "Kerberos-1.2-distributionen"\n'
            report.write_text(original)
            scan_evidence(root)
            self.assertEqual(report.read_text(), original)
            report.write_text(original + f'{key} = "p9rZ4vN2xK7mQ8tL5cB3sF6hJ1wA0"\n')
            with self.assertRaises(subprocess.CalledProcessError):
                scan_evidence(root)
            report.write_text(original)
            (root / "other.txt").write_text(original)
            with self.assertRaises(subprocess.CalledProcessError):
                scan_evidence(root)


    def test_only_public_keydb_resp3_pair_in_known_report_is_normalized(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stem = 'batch-7bca1c4d6afe5c1676e4'
            report = root / stem / (stem + '.sprakcheck.jsonl')
            report.parent.mkdir()
            key = ''.join(('api', '_key'))
            original = f'{key} = "KeyDB", "RESP3-protokollet."\n'
            report.write_text(original)
            scan_evidence(root)
            self.assertEqual(report.read_text(), original)
            report.write_text(original + f'{key} = "p9rZ4vN2xK7mQ8tL5cB3sF6hJ1wA0"\n')
            with self.assertRaises(subprocess.CalledProcessError):
                scan_evidence(root)
            report.write_text(original)
            (root / 'other.txt').write_text(original)
            with self.assertRaises(subprocess.CalledProcessError):
                scan_evidence(root)



if __name__ == "__main__":
    unittest.main()
