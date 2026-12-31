import fcntl, os, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from ddtp_model_http import model_slot

class ForegroundPriorityTests(unittest.TestCase):
 def test_background_defers_to_announced_live_review(self):
  with tempfile.TemporaryDirectory() as tmp:
   path=Path(tmp)/'model'
   with Path(str(path)+'.foreground').open('a') as live:
    fcntl.flock(live,fcntl.LOCK_SH)
    with patch.dict(os.environ,{'DDTP_MODEL_PRIORITY':'background'}):
     with self.assertRaises(TimeoutError):
      with model_slot(path,0):pass
   with patch.dict(os.environ,{'DDTP_MODEL_PRIORITY':'background'}):
    with model_slot(path,0):pass

if __name__=='__main__':unittest.main()
