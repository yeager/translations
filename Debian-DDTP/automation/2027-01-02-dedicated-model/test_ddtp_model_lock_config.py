import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class ModelLockConfigTest(unittest.TestCase):
    def test_explicit_lock_is_scoped_to_process(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "dedicated.lock"
            env = dict(os.environ, DDTP_MODEL_LOCK=str(path))
            result = subprocess.check_output(
                [sys.executable, "-c", "import ddtp_model_http; print(ddtp_model_http.MODEL_LOCK)"],
                env=env, text=True)
            self.assertEqual(result.strip(), str(path))


if __name__ == "__main__":
    unittest.main()
