import json
import shutil
import subprocess
import unittest

from ddtp_svlang_batch import report


@unittest.skipUnless(shutil.which("svlang"), "svlang unavailable")
class SvlangParityTests(unittest.TestCase):
    def test_cli_parity(self):
        for text in (
            "Det här paketet innehåller en samling verktyg.",
            "Biblioteket används för att läsa filer.",
            "Installerar utvecklingsfiler för Tcl/Tk.",
            "Programmet kan köras från kommandoraden.",
        ):
            with self.subTest(text=text):
                result = subprocess.run(
                    ["svlang", "--json", "check", "--text", text],
                    capture_output=True, text=True, timeout=30,
                )
                self.assertIn(result.returncode, (0, 1))
                self.assertEqual(json.loads(result.stdout), report(text))


if __name__ == "__main__":
    unittest.main()
