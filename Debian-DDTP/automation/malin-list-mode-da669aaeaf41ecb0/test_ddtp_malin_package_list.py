import tempfile
import unittest
from pathlib import Path

from ddtp_malin_model_worker import read_package_list


class PackageListTests(unittest.TestCase):
    def read(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "packages.txt"
            path.write_text(text)
            return read_package_list(path)

    def test_exact_names(self):
        self.assertEqual(self.read("libqt6quickwidgets6\nlibstdc++6\n"),
                         {"libqt6quickwidgets6", "libstdc++6"})

    def test_reject_invalid_or_duplicate_names(self):
        for value in ("", "foo\nfoo", "../foo", "foo bar", "-foo", "Foo"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.read(value)

    def test_bound(self):
        self.assertEqual(len(self.read("\n".join(f"pkg{i}" for i in range(20)))), 20)
        with self.assertRaises(ValueError):
            self.read("\n".join(f"pkg{i}" for i in range(21)))


if __name__ == "__main__":
    unittest.main()
