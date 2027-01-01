import fcntl, os, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from ddtp_model_http import model_slot

class ForegroundPriorityTests(unittest.TestCase):
 def test_background_respects_reserved_admission(self):
  with tempfile.TemporaryDirectory() as tmp:
   path=Path(tmp)/'model'
   with Path(str(path)+'.admission').open('a') as gate:
    fcntl.flock(gate,fcntl.LOCK_EX)
    with patch.dict(os.environ,{'DDTP_MODEL_PRIORITY':'background'}):
     with self.assertRaises(TimeoutError):
      with model_slot(path,0):pass
   with patch.dict(os.environ,{'DDTP_MODEL_PRIORITY':'background'}):
    with model_slot(path,0):pass

if __name__=='__main__':unittest.main()
